import json
s=json.load(open('script.json'))
def setcut(n,beats,vo,ends):
 film=s[n]
 for a,b,item in zip(beats,beats[1:],film['shots']):item.update(start_s=a,end_s=b)
 for a,b,item in zip(vo,ends,film['captions']):item.update(start_s=a,end_s=b)
setcut('short',[0,1.8,3.8,6.9,11.3,15],[.15,3.88,7.25,11.38],[3.27,6.14,10.54,15])
setcut('long',[0,2.3,5.3,9.6,13.2,16.6,21.7,23.7,26.8,30.4,34,37,39.8,43.6,48.3,52],
[.22,2.42,5.6,9.88,13.44,17.41,21.84,27.08,30.62,34.24,37.18,40.14,44.02,48.42],
[2.24,4.91,9.21,12.89,16.05,20.95,26.23,30.05,33.91,36.84,39.58,43.04,47.84,52])
s['long']['supers']=[dict(start_s=43.6,end_s=48.3,text='Etsy Star Seller / 4.9 average / About 7,900 sales'),dict(start_s=34,end_s=37,text='Deck preview')]
json.dump(s,open('script.json','w'),indent=2)
