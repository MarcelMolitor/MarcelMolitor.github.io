(() => {
  const panel = document.getElementById("publication-metrics");
  if (!panel) return;
  const de = document.documentElement.lang === "de";
  const tr = (en, german) => de ? german : en;
  const el = (tag, text) => {const node=document.createElement(tag);node.textContent=text;return node;};
  const format = new Intl.NumberFormat(de?"de-DE":"en-US");
  const count = v => Number.isSafeInteger(v)&&v>=0?format.format(v):"—";
  const timestamp = v => {const d=new Date(v);return typeof v==="string"&&Number.isFinite(d.getTime())?d.toLocaleString(de?"de-DE":"en-GB"):"—";};
  fetch("publication-metrics.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw Error("HTTP");return r.json();}).then(data=>{
    if(data.schema_version!==1||!Array.isArray(data.records))throw Error("Schema");
    const result = document.createDocumentFragment();
    const rows=data.records;
    result.append(el("p",tr("Last API attempt: ","Letzter API-Abruf: ")+timestamp(data.checked_at)));
    const fresh=rows.every(r=>r.zenodo_status==="ok");
    if(!fresh)result.append(el("p",tr("Some statistics are cached, unavailable or require review; see each record below.","Einige Statistiken sind zwischengespeichert, nicht verfügbar oder prüfbedürftig; siehe einzelne Einträge.")));
    const orcidKind = row => {
      if(data.orcid_api_status!=="ok")return "unavailable";
      if(row.orcid_status==="present"){
        if(row.orcid_match_type==="version"||row.orcid_match_type==="concept")return row.orcid_match_type;
        return "unclear";
      }
      return row.orcid_status==="not_publicly_found"?"not_publicly_found":"unavailable";
    };
    if(!rows.length){
      result.append(el("p",tr("No publication metrics records available.","Keine Publikationsstatistik-Einträge verfügbar.")));
    }else if(data.orcid_api_status==="ok"){
      const tally={version:0,concept:0,not_publicly_found:0,unclear:0,unavailable:0};
      for(const row of rows)tally[orcidKind(row)]++;
      result.append(el("p","ORCID: "+count(tally.version)+tr(" version DOI · "," Versions-DOI · ")+count(tally.concept)+tr(" concept DOI · "," Konzept-DOI · ")+count(tally.not_publicly_found)+tr(" not publicly found · "," öffentlich nicht gefunden · ")+count(tally.unclear+tally.unavailable)+tr(" unresolved"," ungeklärt")));
    }else{
      result.append(el("p",tr("ORCID API not yet verified or unavailable.","ORCID-API noch nicht bestätigt oder nicht erreichbar.")));
    }
    const orcidLabel = row => {
      switch(orcidKind(row)){
        case "version":return tr("ORCID version DOI confirmed","ORCID-Versions-DOI bestätigt");
        case "concept":return tr("ORCID concept DOI confirmed (version not separately confirmed)","ORCID-Konzept-DOI bestätigt (Version nicht separat bestätigt)");
        case "not_publicly_found":return tr("DOI not publicly found","DOI öffentlich nicht gefunden");
        case "unclear":return tr("ORCID match type unclear","ORCID-Treffertyp ungeklärt");
        default:return tr("ORCID not checked","ORCID nicht geprüft");
      }
    };
    const list=document.createElement("ul");
    for(const row of rows){
      const li=document.createElement("li"), link=el("a",de?row.label_de:row.label_en);
      if(/^10\.5281\/zenodo\.[0-9]+$/.test(row.doi)){link.href="https://doi.org/"+row.doi;li.append(link);}
      else li.append(el("span",link.textContent));
      const usable=row.zenodo_status==="ok"||row.zenodo_status==="stale";
      const stats=usable?row.stats:null;
      li.append(el("span"," — "+count(stats?.views)+tr(" views · "," Aufrufe · ")+count(stats?.downloads)+tr(" downloads"," Downloads")));
      const status=orcidLabel(row);
      const sourceStatus=row.zenodo_status==="ok"?tr("Zenodo checked","Zenodo geprüft"):row.zenodo_status==="stale"?tr("Cached counters","Zwischengespeicherte Zähler"):row.zenodo_status==="association_review"?tr("Archive association requires review","Archivzuordnung muss geprüft werden"):row.zenodo_status==="invalid_stats"?tr("Invalid counters","Ungültige Zähler"):tr("Counters unavailable","Zähler nicht verfügbar");
      li.append(el("small"," · "+status+" · "+sourceStatus+(usable?" · "+timestamp(row.stats_checked_at):"")));
      list.append(li);
    }
    result.append(list,el("p",tr("Counters are Zenodo record totals, not distinct people or citations. A missing public ORCID match does not prove a work is absent from a private profile.","Zenodo-Zähler sind Record-Gesamtzahlen, keine individuellen Personen oder Zitationen. Ein fehlender öffentlicher ORCID-Treffer beweist nicht, dass ein Werk im privaten Profil fehlt.")));
    panel.replaceChildren(result);
  }).catch(()=>{panel.textContent=tr("Statistics temporarily unavailable.","Statistiken vorübergehend nicht verfügbar.");});
})();