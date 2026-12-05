stock_prices={'companyy':'qrst','price':23}
# type(stock_prices)
# print(stock_prices)
# print(stock_prices.keys())
# stock_prices['option']='buy'
# print(stock_prices)
# stock_prices['prices']=[123,224,4456,2434]
# print(stock_prices)
# # update the value
# stock_prices['price']=25
# print(stock_prices)

#mehtods of dictionary
print(stock_prices.get('price'))
print(stock_prices.items())
stock_prices.values()
stock_prices.keys()

dic={'company':'Laf','price':125}
listt= list(dic.values())
listt

s='A featues contract is a'
w=s.split()
c={}
for w in s:
    if w in c:
        c[w]+=1
    else: c[w]=1
print(c)