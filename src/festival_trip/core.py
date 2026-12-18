"""ARA 1890 Festival Trip Planner — core (stdlib only)."""
from datetime import date
REF="2026-12-18"
def demo_data():
    return {"travelers":2,"budget":1600,"reference_date":REF,"festivals":[
      {"name":"Solstice Lights Festival","city":"Porto Azul","start":"2027-07-10","end":"2027-07-12","ticket":180,"lodging_night":90,"travel":140},
      {"name":"Riverbend Folk Weekend","city":"Vila Serena","start":"2027-07-11","end":"2027-07-13","ticket":120,"lodging_night":70,"travel":95},
      {"name":"Highland Jazz Days","city":"Serra Alta","start":"2027-08-21","end":"2027-08-24","ticket":240,"lodging_night":110,"travel":210},
      {"name":"Coastal Cinema Nights","city":"Baia Clara","start":"2027-09-04","end":"2027-09-06","ticket":90,"lodging_night":85,"travel":60}]}
def _d(v):
    y,m,d=(int(x) for x in str(v).split("-")); return date(y,m,d)
def plan(data):
    travelers=int(data.get("travelers",1)); budget=float(data.get("budget",0))
    ref=_d(data.get("reference_date",REF)); fests=data.get("festivals") or []
    if travelers<1: raise ValueError("travelers must be >= 1")
    if not fests: raise ValueError("no festivals")
    items=[]; spans=[]
    for f in fests:
        start,end=_d(f["start"]),_d(f["end"])
        if end<start: raise ValueError("end before start: "+str(f.get("name")))
        days=(end-start).days+1; nights=days  # arrive the eve, leave after the last night
        per=float(f["ticket"])+float(f["lodging_night"])*nights+float(f["travel"])
        if per<0: raise ValueError("negative cost")
        spans.append((f["name"],start,end))
        items.append({"name":f["name"],"sub":f"{f['city']} · {f['start']} → {f['end']}",
          "cost":round(per,2),"metric":days,"badge":f"{(start-ref).days} days away",
          "city":f["city"],"days":days,"nights":nights,"per_person":round(per,2),
          "total":round(per*travelers,2),"cost_per_day":round(per/days,2),
          "days_until":(start-ref).days,"within_budget":per*travelers<=budget if budget else None})
    overlaps=[]
    for i in range(len(spans)):
        for j in range(i+1,len(spans)):
            if spans[i][1]<=spans[j][2] and spans[j][1]<=spans[i][2]:
                overlaps.append([spans[i][0],spans[j][0]])
    ranked=sorted(items,key=lambda x:x["cost_per_day"])
    return {"items":items,"travelers":travelers,"budget":budget,"overlaps":overlaps,
      "best_value":ranked[0]["name"],"cheapest_total":min(x["total"] for x in items),
      "within_budget":[x["name"] for x in items if x["within_budget"]]}
def chart_svg(result):
    items=result["items"]; mx=max(x["cost"] for x in items) or 1
    rows=[]
    for i,x in enumerate(items):
        y=70+i*64; w=520*x["cost"]/mx
        rows.append(f'<text x="24" y="{y+22}" fill="#e8eef7" font-size="17">{x["name"]}</text>'
          f'<rect x="24" y="{y+30}" width="{w:.2f}" height="20" rx="9" fill="#e879f9"/>'
          f'<text x="{34+w:.2f}" y="{y+46}" fill="#fbbf24" font-size="16">{x["cost"]:.2f}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360">'
      '<rect width="760" height="360" fill="#0d1424"/>'
      '<text x="24" y="40" fill="#ffffff" font-size="23" font-weight="bold">ARA 1890 · cost per person by festival</text>'
      +"".join(rows)+"</svg>\n")
def show(result,lang="en"):
    titles={"en":"ARA 1890 — Festival Trip Planner (demo, 2026-12-18)",
      "pt":"ARA 1890 — Planejador de Viagem a Festivais (demo, 2026-12-18)",
      "es":"ARA 1890 — Planificador de Viaje a Festivales (demo, 2026-12-18)"}
    lines=[titles.get(lang,titles["en"])]
    for x in result["items"]:
        lines.append(f"- {x['name']:<26} {x['days']}d · {x['nights']} nights · per person {x['per_person']:.2f} · total {x['total']:.2f} · {x['cost_per_day']:.2f}/day · in {x['days_until']} days")
    for a,b in result["overlaps"]: lines.append(f"! overlap: {a} x {b} (pick one)")
    lines.append(f"{len(result['items'])} festivals · best value {result['best_value']} · cheapest total {result['cheapest_total']:.2f} · within budget: {', '.join(result['within_budget']) or 'none'}")
    return "\n".join(lines)
