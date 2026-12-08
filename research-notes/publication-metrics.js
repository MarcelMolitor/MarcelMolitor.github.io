(() => {
  const panel = document.getElementById("publication-metrics");
  if (!panel) return;
  const de = document.documentElement.lang === "de";
  const tr = (en, german) => de ? german : en;
  const el = (tag, text) => {const node=document.createElement(tag);node.textContent=text;return node;};
  const format = new Intl.NumberFormat(de?"de-DE":"en-US");
  const count = v => Number.isSafeInteger(v)&&v>=0?format.format(v):"—";
  fetch("publication-metrics.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw Error("HTTP");return r.json();}).then(data=>{
    if(data.schema_version!==1||!Array.isArray(data.records))throw Error("Schema");
    const result = document.createDocumentFragment();
    const rows=data.records;
    result.append(el("p",tr("Last API attempt: ","Letzter API-Abruf: ")+(data.checked_at?new Date(data.checked_at).toLocaleString(de?"de-DE":"en-GB"):"—")));
    const fresh=rows.every(r=>r.zenodo_status==="ok");
    if(!fresh)result.append(el("p",tr("Some statistics are cached or unavailable; see individual timestamps.","Einige Statistiken sind zwischengespeichert oder fehlen; siehe Einzelzeitstempel.")));
    const confirmed=rows.filter(r=>r.orcid_status==="present").length;
    result.append(el("p",data.orcid_api_status==="ok"?tr("Public ORCID DOI matches: ","Öffentlich bestätigte ORCID-DOIs: ")+confirmed+"/"+rows.length:tr("ORCID API not yet verified or unavailable.","ORCID-API noch nicht bestätigt oder nicht erreichbar.")));
    const list=document.createElement("ul");
    for(const row of rows){
      const li=document.createElement("li"), link=el("a",de?row.label_de:row.label_en);
      if(/^10\.5281\/zenodo\.[0-9]+$/.test(row.doi)){link.href="https://doi.org/"+row.doi;li.append(link);}
      else li.append(el("span",link.textContent));
      li.append(el("span"," — "+count(row.stats?.views)+tr(" views · "," Aufrufe · ")+count(row.stats?.downloads)+tr(" downloads"," Downloads")));
      const status=row.orcid_status==="present"?tr("ORCID confirmed","ORCID bestätigt"):row.orcid_status==="not_publicly_found"?tr("DOI not publicly found","DOI öffentlich nicht gefunden"):tr("ORCID not checked","ORCID nicht geprüft");
      li.append(el("small"," · "+status+" · "+(row.stats_checked_at?new Date(row.stats_checked_at).toLocaleString(de?"de-DE":"en-GB"):"—")));
      list.append(li);
    }
    result.append(list,el("p",tr("Counters are Zenodo record totals, not distinct people or citations. A missing public ORCID match does not prove a work is absent from a private profile.","Zenodo-Zähler sind Record-Gesamtzahlen, keine individuellen Personen oder Zitationen. Ein fehlender öffentlicher ORCID-Treffer beweist nicht, dass ein Werk im privaten Profil fehlt.")));
    panel.replaceChildren(result);
  }).catch(()=>{panel.textContent=tr("Statistics temporarily unavailable.","Statistiken vorübergehend nicht verfügbar.");});
})();