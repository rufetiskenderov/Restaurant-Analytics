# 🍽️ Restoran Şəbəkəsi Satış Analizi (Bakı, 2024–2026)

Data Analytics layihəsi: 3 filiallı restoran şəbəkəsinin satış, kanal, müştəri və menyu analizi.

> **Qeyd:** Bütün məlumatlar akademik və portfolio məqsədləri üçün **simulyasiya** olunmuşdur (Python ilə yaradılıb).

## 📁 Fayllar

| Fayl | Təsvir |
|---|---|
| `dim_branches.csv` | Filiallar (ad, rayon, oturacaq sayı) |
| `dim_menu.csv` | Menyu (kateqoriya, qiymət, maya dəyəri) |
| `dim_channels.csv` | Satış kanalları və komissiya faizi |
| `dim_customers.csv` | Müştərilər (seqment, yaş, cins, zona) |
| `dim_date.csv` | Tarix cədvəli |
| `fact_orders.csv` | Sifarişlər (məbləğ, status, reytinq) |
| `fact_order_items.csv` | Sifariş sətirləri (məhsul, say) |
| `generate_data.py` | Datanı yaradan kod |

## 🧩 Data modeli (Star Schema)
`fact_orders` ← `dim_branches`, `dim_channels`, `dim_customers`, `dim_date`
`fact_order_items` ← `fact_orders`, `dim_menu`

## 📊 Analiz sualları
1. Aylıq və illik gəlir necə dəyişir? Hansı mövsümdə pik var?
2. Hansı filial daha çox gəlir gətirir?
3. Wolt və Bolt Food komissiyalarından sonra xalis gəlir nə qədərdir?
4. Ən çox satılan və ən çox mənfəət gətirən məhsullar hansılardır?
5. Ləğv faizi hansı kanalda yüksəkdir?
6. VIP müştərilər gəlirin neçə faizini verir?
7. Gün ərzində ən yüklü saatlar hansılardır?

## 🛠️ İstifadə olunan alətlər
Python, Excel / Power BI, SQL

## 👤 Müəllif
Universitet:Bakı Biznes Universiteti  Fənn:Verilənlərin strukturu və alqoritmlər  
Müəllim:Ramin Kazımov  
Tələbə:Rüfət İskəndərov
