import pandas as pd, numpy as np, random
from datetime import date, timedelta
random.seed(42); np.random.seed(42)

# dim_branches
branches = pd.DataFrame([
 (1,"Nizami filialı","Nəsimi",60,"2023-06-01"),
 (2,"Dənizkənarı filial","Səbail",90,"2023-09-15"),
 (3,"28 Mall filialı","Nərimanov",120,"2024-03-01")],
 columns=["branch_id","branch_name","district","seat_count","open_date"])

# dim_menu
menu = [
 ("Qutab","Əsas yeməklər",4.5,1.6),("Plov","Əsas yeməklər",16,6.5),("Dolma","Əsas yeməklər",12,4.8),
 ("Küftə-bozbaş","Əsas yeməklər",11,4.2),("Şeşlik","Əsas yeməklər",22,10),("Lülə kabab","Əsas yeməklər",14,6),
 ("Düşbərə","Şorbalar",9,3.2),("Mərcimək şorbası","Şorbalar",6,1.8),
 ("Çoban salatı","Salatlar",7,2),("Sezar salatı","Salatlar",11,4),
 ("Pitsa Margarita","Fast food",13,4.5),("Burger","Fast food",12,5),
 ("Paxlava","Desertlər",6,2),("Şəkərbura","Desertlər",5,1.5),("Çizkeyk","Desertlər",8,3),
 ("Azərbaycan çayı","İçkilər",3,0.4),("Qəhvə (Latte)","İçkilər",5.5,1.2),("Limonad","İçkilər",5,1.1),("Ayran","İçkilər",3.5,1)]
dim_menu = pd.DataFrame([(i+1,)+m for i,m in enumerate(menu)],columns=["item_id","item_name","category","unit_price","unit_cost"])

# dim_channels
channels = pd.DataFrame([
 (1,"Zalda (Dine-in)",0.0),(2,"Wolt",0.28),(3,"Bolt Food",0.25),(4,"Öz çatdırılma",0.0),(5,"Özünü götür (Takeaway)",0.0)],
 columns=["channel_id","channel_name","commission_rate"])

# dim_customers
n_cust=1500
segs=["Yeni","Daimi","VIP"]
dim_customers = pd.DataFrame({
 "customer_id":range(1,n_cust+1),
 "segment":np.random.choice(segs,n_cust,p=[.55,.35,.10]),
 "age_group":np.random.choice(["18-24","25-34","35-44","45+"],n_cust,p=[.22,.38,.25,.15]),
 "gender":np.random.choice(["Qadın","Kişi"],n_cust),
 "city_zone":np.random.choice(["Mərkəz","Yasamal","Nərimanov","Xətai","Binəqədi","Digər"],n_cust,p=[.3,.2,.15,.15,.1,.1])})

# dim_date
d0,d1=date(2024,1,1),date(2026,12,31)
days=[d0+timedelta(i) for i in range((d1-d0).days+1)]
az_months=["Yanvar","Fevral","Mart","Aprel","May","İyun","İyul","Avqust","Sentyabr","Oktyabr","Noyabr","Dekabr"]
az_days=["Bazar ertəsi","Çərşənbə axşamı","Çərşənbə","Cümə axşamı","Cümə","Şənbə","Bazar"]
dim_date = pd.DataFrame({"date":days})
dim_date["year"]=[d.year for d in days]; dim_date["quarter"]=[(d.month-1)//3+1 for d in days]
dim_date["month_no"]=[d.month for d in days]; dim_date["month_name"]=[az_months[d.month-1] for d in days]
dim_date["day_name"]=[az_days[d.weekday()] for d in days]
dim_date["is_weekend"]=[d.weekday()>=5 for d in days]
dim_date["is_weekend"]=dim_date["is_weekend"].astype(int)

# seasonality (Baku: summer tourism + Novruz + new year)
mseas={1:.85,2:.85,3:1.1,4:.95,5:1.0,6:1.1,7:1.3,8:1.3,9:1.0,10:.95,11:.9,12:1.15}
bw={1:1.0,2:1.15,3:1.2}
rows=[];items=[];oid=1
cat_w=dim_menu.set_index("item_id")
for d in days:
    for b in (1,2,3):
        if b==3 and d<date(2024,3,1): continue
        base=22*bw[b]*mseas[d.month]*(1.35 if d.weekday()>=4 else 1.0)*(1+0.06*(d.year-2024))
        n=max(3,int(np.random.poisson(base)))
        for _ in range(n):
            ch=np.random.choice([1,2,3,4,5],p=[.52,.2,.12,.08,.08])
            cust=int(np.random.randint(1,n_cust+1))
            hour=int(np.random.choice([8,9,10,12,13,14,15,18,19,20,21,22],p=[.04,.05,.05,.15,.17,.08,.04,.1,.14,.1,.05,.03]))
            k=int(np.random.choice([1,2,3,4,5],p=[.15,.35,.28,.14,.08]))
            chosen=np.random.choice(dim_menu.item_id,k,replace=False)
            tot=0
            for it in chosen:
                q=int(np.random.choice([1,2,3],p=[.7,.22,.08]))
                price=cat_w.loc[it,"unit_price"]
                items.append((oid,int(it),q,price,round(price*q,2)))
                tot+=price*q
            disc=0.1 if (dim_customers.loc[cust-1,"segment"]=="VIP") else 0.0
            tot=round(tot*(1-disc),2)
            rating=int(np.random.choice([1,2,3,4,5],p=[.02,.04,.14,.38,.42])) if np.random.rand()<.45 else None
            status="Ləğv edildi" if np.random.rand()<(.06 if ch in (2,3) else .03) else "Tamamlandı"
            rows.append((oid,d.isoformat(),hour,b,ch,cust,k,disc,tot,status,rating))
            oid+=1
fact_orders=pd.DataFrame(rows,columns=["order_id","date","hour","branch_id","channel_id","customer_id","items_count","discount_rate","total_amount","status","rating"])
fact_items=pd.DataFrame(items,columns=["order_id","item_id","quantity","unit_price","line_total"])

for name,df in [("dim_branches",branches),("dim_menu",dim_menu),("dim_channels",channels),("dim_customers",dim_customers),("dim_date",dim_date),("fact_orders",fact_orders),("fact_order_items",fact_items)]:
    df.to_csv(f"{name}.csv",index=False,encoding="utf-8-sig")
    print(name,len(df))
c=fact_orders[fact_orders.status=="Tamamlandı"]
print("Revenue",round(c.total_amount.sum()), "AOV",round(c.total_amount.mean(),2))
print(c.groupby(c.date.str[:4]).total_amount.sum().round())
