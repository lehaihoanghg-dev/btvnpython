import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#bai1
df = pd.read_csv("./sinhvien.csv")
print(df.head(5))
print(df.shape)
print(df["class"].value_counts())
mon = ["giải tích" , "triết" , "dstt"]
print(df[mon].isnull().sum())
#bai2 T-T
df["average"] = (df["giải tích"] + df["triết"] + df["dstt"]) / 3
top3 = df.dropna(subset = ["average"]).sort_values("average" , ascending = False).head(3)
print(top3[["name" , "class" , "average"]].round(2))

#bia3
df_filled = df.copy()
df_filled[mon] = df_filled[mon].fillna(df_filled[mon].median())
df_filled["average"] = (df_filled["giải tích"] + df_filled["triết"] + df_filled["dstt"]) / 3
df_filled.to_csv("sinhvien_ketqua.csv" , index = False , encoding = "utf-8-sig")
#bai4
dtb = df.groupby("class")["dstt"].mean()
print(dtb)
fig , axes = plt.subplots(1,2)
axes[0].bar(dtb.index , dtb)
axes[0].set(title = "diem dstt theo lop" , xlabel = 'lop' , ylabel = "diem" , ylim = (0,10))
axes[1].hist(df["dstt"].dropna() , bins=[0,2,4,6,8,10])
axes[1].set(title="Phan bo diem DSTT", xlabel="Diem", ylabel="So sinh vien")
plt.savefig("bao_cao_diem.png")
plt.show()

#bai5
tuan = [1, 2, 3, 4, 5]
plt.plot(tuan, [3, 5, 4, 6, 8], marker="o", label="An")
plt.plot(tuan, [2, 3, 5, 5, 6], marker="s", label="Binh")
plt.xticks(tuan)
plt.legend()
plt.grid()
plt.savefig("gio_tu_hoc.png")
plt.show()

#bai6
for lop, nhom in df.dropna(subset=["giải tích", "dstt"]).groupby("class"):
    plt.scatter(nhom["giải tích"], nhom["dstt"], label=lop)
plt.gca().set(xlabel="Giai tich", ylabel="DSTT", xlim=(0, 10), ylim=(0, 10))
plt.legend()
plt.savefig("diem_hai_mon.png")
plt.show()


print("An tang tu 3 len 8 gio (giam o tuan 3), Binh tang tu 2 len 6 gio (khong giam).")
print("Diem Giai tich cang cao thi DSTT thuong cang cao.")
print("Lop co DSTT trung binh cao nhat:", dtb.idxmax())
print("Dien diem thieu khong doi average cua ban du diem, ban thieu diem co them average uoc luong")