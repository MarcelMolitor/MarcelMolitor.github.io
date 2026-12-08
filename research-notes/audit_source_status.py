"""Conservative Crossref update screening; absence of flags is not clearance."""
import argparse
import datetime
import json
from urllib.parse import quote, urlencode
import time
import xml.etree.ElementTree as ET
from urllib.request import Request, urlopen


def classify(record):
    updates = record.get('updated-by', [])
    if not isinstance(updates, list):
        raise ValueError('unexpected updated-by format')
    kinds = [str(x.get('type', '')).lower() for x in updates]
    if any('retract' in k or 'withdraw' in k for k in kinds):
        return 'retraction_or_withdrawal_flag'
    if updates:
        return 'update_requires_review'
    return 'no_update_reported_not_clearance'


def audit(doi):
    result = {'doi': doi, 'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        url = 'https://api.crossref.org/works/' + quote(doi, safe='')
        with urlopen(Request(url, headers={'User-Agent': 'MOLITORResearchSourceAudit/1.0'}), timeout=15) as response:
            record = json.load(response)['message']
        if record['DOI'].lower() != doi.lower():
            raise ValueError('DOI mismatch')
        result.update(status=classify(record), updates=record.get('updated-by', []), source=url)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        result.update(status='unverified', error=str(exc))
    return result


def classify_pubmed(article):
    types = {x.text for x in article.findall('.//PublicationType')}
    refs = {x.get('RefType') for x in article.findall('.//CommentsCorrections')}
    if 'Retracted Publication' in types or refs & {'RetractionIn', 'RetractedandRepublishedIn'}:
        return 'retraction_or_withdrawal_flag'
    if refs & {'ErratumIn', 'ExpressionOfConcernIn', 'CorrectedandRepublishedIn', 'UpdateIn', 'RetractionOf', 'RetractedandRepublishedFrom'} or types & {'Retraction of Publication', 'Published Erratum', 'Expression of Concern'}:
        return 'update_requires_review'
    return 'no_update_reported_not_clearance'


def audit_pubmed(doi):
    result = {'doi': doi, 'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    base = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
    try:
        search = base + 'esearch.fcgi?' + urlencode({'db': 'pubmed', 'term': '"' + doi + '"[AID]', 'retmode': 'json', 'retmax': 20})
        with urlopen(search, timeout=20) as response:
            found = json.load(response)['esearchresult']
        ids = found['idlist']
        if not ids or int(found['count']) > len(ids):
            raise ValueError('no complete PubMed DOI match set')
        time.sleep(0.4)
        fetch = base + 'efetch.fcgi?' + urlencode({'db': 'pubmed', 'id': ','.join(ids), 'retmode': 'xml'})
        with urlopen(fetch, timeout=20) as response:
            root = ET.fromstring(response.read())
        matches = [a for a in root.findall('PubmedArticle') if any((x.text or '').lower() == doi.lower() for x in a.findall(".//PubmedData/ArticleIdList/ArticleId[@IdType='doi']"))]
        if len(matches) != 1:
            raise ValueError('PubMed DOI match absent or ambiguous')
        article = matches[0]
        pmid = article.findtext('MedlineCitation/PMID')
        result.update(status=classify_pubmed(article), pmid=pmid, source='https://pubmed.ncbi.nlm.nih.gov/' + pmid + '/', relations=[{'type': x.get('RefType'), 'pmid': x.findtext('PMID')} for x in article.findall('.//CommentsCorrections')])
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ET.ParseError) as exc:
        result.update(status='unverified', error=str(exc))
    finally:
        time.sleep(0.4)
    return result


def self_test():
    cases = [({}, 'no_update_reported_not_clearance'),
             ({'updated-by': [{'type': 'retraction'}]}, 'retraction_or_withdrawal_flag'),
             ({'updated-by': [{'type': 'withdrawal'}]}, 'retraction_or_withdrawal_flag'),
             ({'updated-by': [{'type': 'correction'}]}, 'update_requires_review'),
             ({'updated-by': [{'type': 'expression-of-concern'}]}, 'update_requires_review'),
             ({'updated-by': [{}]}, 'update_requires_review')]
    for record, expected in cases:
        assert classify(record) == expected
    pubmed_cases = [('<A/>', 'no_update_reported_not_clearance'),
                    ('<A><PublicationType>Retracted Publication</PublicationType></A>', 'retraction_or_withdrawal_flag'),
                    ('<A><CommentsCorrections RefType="RetractionIn"/></A>', 'retraction_or_withdrawal_flag'),
                    ('<A><CommentsCorrections RefType="ErratumIn"/></A>', 'update_requires_review'),
                    ('<A><CommentsCorrections RefType="ExpressionOfConcernIn"/></A>', 'update_requires_review'),
                    ('<A><CommentsCorrections RefType="CommentIn"/></A>', 'no_update_reported_not_clearance')]
    for xml, expected in pubmed_cases:
        assert classify_pubmed(ET.fromstring(xml)) == expected
    print(f'{len(cases) + len(pubmed_cases)} synthetic classification tests passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('doi', nargs='*')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.doi:
        print(json.dumps([{'doi': d, 'crossref': audit(d), 'pubmed': audit_pubmed(d)} for d in args.doi], indent=2))
