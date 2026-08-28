import json,re,time,os
from datetime import datetime,timedelta
from pathlib import Path
import requests
BASE='https://www.bi.go.id/hargapangan'
COM=[('com_1','Beras Kualitas Bawah I','beras-kualitas-bawah-i'),('com_2','Beras Kualitas Bawah II','beras-kualitas-bawah-ii'),('com_3','Beras Kualitas Medium I','beras-kualitas-medium-i'),('com_4','Beras Kualitas Medium II','beras-kualitas-medium-ii'),('com_5','Beras Kualitas Super I','beras-kualitas-super-i'),('com_6','Beras Kualitas Super II','beras-kualitas-super-ii'),('com_7','Daging Ayam Ras Segar','daging-ayam-ras-segar'),('com_8','Daging Sapi Kualitas 1','daging-sapi-kualitas-1'),('com_9','Daging Sapi Kualitas 2','daging-sapi-kualitas-2'),('com_10','Telur Ayam Ras Segar','telur-ayam-ras-segar'),('com_11','Bawang Merah Ukuran Sedang','bawang-merah-ukuran-sedang'),('com_12','Bawang Putih Ukuran Sedang','bawang-putih-ukuran-sedang'),('com_13','Cabai Merah Besar','cabai-merah-besar'),('com_14','Cabai Merah Keriting','cabai-merah-keriting'),('com_15','Cabai Rawit Hijau','cabai-rawit-hijau'),('com_16','Cabai Rawit Merah','cabai-rawit-merah'),('com_17','Minyak Goreng Curah','minyak-goreng-curah'),('com_18','Minyak Goreng Kemasan Bermerek 1','minyak-goreng-kemasan-bermerek-1'),('com_19','Minyak Goreng Kemasan Bermerek 2','minyak-goreng-kemasan-bermerek-2'),('com_20','Gula Pasir Kualitas Premium','gula-pasir-kualitas-premium'),('com_21','Gula Pasir Lokal','gula-pasir-lokal')]
MAP={'Aceh':'11','Sumatera Utara':'12','Sumatera Barat':'13','Riau':'14','Kepulauan Riau':'21','Jambi':'15','Bengkulu':'17','Sumatera Selatan':'16','Kep. Bangka Belitung':'19','Lampung':'18','Banten':'36','Jawa Barat':'32','DKI Jakarta':'31','Jawa Tengah':'33','DI Yogyakarta':'34','Jawa Timur':'35','Bali':'51','Nusa Tenggara Barat':'52','Nusa Tenggara Timur':'53','Kalimantan Barat':'61','Kalimantan Selatan':'63','Kalimantan Tengah':'62','Kalimantan Timur':'64','Kalimantan Utara':'65','Gorontalo':'75','Sulawesi Selatan':'73','Sulawesi Tenggara':'74','Sulawesi Tengah':'72','Sulawesi Utara':'71','Sulawesi Barat':'76','Maluku':'81','Maluku Utara':'82','Papua':'91','Papua Barat':'92','Papua Barat Daya':'96','Papua Selatan':'93','Papua Tengah':'94','Papua Pegunungan':'95'}
s=requests.Session();s.headers.update({'User-Agent':'Mozilla/5.0','Accept':'application/json, text/javascript, */*; q=0.01','X-Requested-With':'XMLHttpRequest','Referer':f'{BASE}/TabelHarga/PasarTradisionalKomoditas'})
s.get(BASE,timeout=60)
end=datetime.now(); start=end-timedelta(days=3); rows=[]
for cid,name,slug in COM:
 u=f'{BASE}/WebSite/TabelHarga/GetGridDataKomoditas'; params={'price_type_id':'1','comcat_id':cid,'province_id':'','regency_id':'','showKota':'false','showPasar':'false','tipe_laporan':'1','start_date':start.strftime('%Y-%m-%d'),'end_date':end.strftime('%Y-%m-%d'),'_':int(time.time()*1000)}
 try:
  j=s.get(u,params=params,timeout=40).json()
  for row in j.get('data',[]):
   p=str(row.get('name','')).strip()
   if p not in MAP or row.get('level')==0: continue
   for k,v in row.items():
    m=re.match(r'^(\d{2})/(\d{2})/(\d{4})$',k)
    if not m or v in ('-','0',None,''): continue
    try: price=int(str(v).replace('.','').replace(',','').strip())
    except: continue
    if price>0: rows.append({'date':f'{m.group(3)}-{m.group(2)}-{m.group(1)}','province':p,'commodity':name,'slug':slug,'price':price,'market':'traditional','source':'bi'})
 except Exception as e: print('skip',slug,e)
 time.sleep(.3)
path=Path('public/data/prices.json'); path.parent.mkdir(parents=True,exist_ok=True)
old={'updatedAt':'','source':'Bank Indonesia PIHPS','rows':[]}
if path.exists():
 try: old=json.loads(path.read_text())
 except: pass
keep=[r for r in old.get('rows',[]) if r.get('date','') >= (datetime.now()-timedelta(days=75)).strftime('%Y-%m-%d')]
by={(r['date'],r['province'],r['slug'],r['market']):r for r in keep}
for r in rows: by[(r['date'],r['province'],r['slug'],r['market'])]=r
out={'updatedAt':datetime.now().isoformat(),'source':'Bank Indonesia PIHPS','rows':list(by.values())}
path.write_text(json.dumps(out,ensure_ascii=False,separators=(',',':')))
print('saved',len(out['rows']))
