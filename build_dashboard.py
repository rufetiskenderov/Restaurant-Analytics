import pandas as pd, json
o=pd.read_csv("fact_orders.csv"); it=pd.read_csv("fact_order_items.csv")
m=pd.read_csv("dim_menu.csv"); ch=pd.read_csv("dim_channels.csv"); br=pd.read_csv("dim_branches.csv")
o["year"]=o.date.str[:4].astype(int); o["month"]=o.date.str[5:7].astype(int)
c=o[o.status=="Tamamlandı"].merge(ch,on="channel_id").merge(br,on="branch_id")
c["comm"]=c.total_amount*c.commission_rate
ci=it.merge(c[["order_id","year"]],on="order_id").merge(m,on="item_id")
def pack(c,o,ci):
    r=lambda x:[round(float(v)) for v in x]
    g=lambda s:s.sort_values(ascending=False)
    chn=g(c.groupby("channel_name").total_amount.sum()); brn=g(c.groupby("branch_name").total_amount.sum())
    cat=g(ci.groupby("category").line_total.sum()); top=g(ci.groupby("item_name").line_total.sum()).head(8)
    hr=c.groupby("hour").total_amount.sum().reindex(range(8,23),fill_value=0)
    mo=c.groupby("month").total_amount.sum().reindex(range(1,13),fill_value=0)
    cancel=(o.status!="Tamamlandı").mean()*100
    return dict(rev=round(c.total_amount.sum()),orders=len(c),aov=round(c.total_amount.mean(),1),
      cancel=round(cancel,1),rating=round(o.rating.mean(),2),comm=round(c.comm.sum()),
      months=r(mo),ch=[list(chn.index),r(chn)],br=[list(brn.index),r(brn)],cat=[list(cat.index),r(cat)],
      top=[list(top.index),r(top)],hr=[list(hr.index),r(hr)])
D={"all":pack(c,o,ci)}
for y in (2024,2025,2026): D[str(y)]=pack(c[c.year==y],o[o.year==y],ci[ci.year==y])
html=open("tpl.html",encoding="utf-8").read().replace("__DATA__",json.dumps(D,ensure_ascii=False))
open("dashboard.html","w",encoding="utf-8").write(html); print(len(html))
