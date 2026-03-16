#Dictionary me Key:value format me collection save hota h

dic={
    "harry":50,
    "Amit":80,
    13:504,
}

print(dic)
print(type(dic))
print(dic["Amit"])

#Methods
print(dic.items())
print(dic.keys())
print(dic.values())
# dic["Varun"]=dic.pop(13)
# print(dic) key ko change krke value same rakhne ke liye
#values ko change krne ke liye/ kuch extra add krne ke liye update ka use krenge
dic.update({"Amit":50})
print(dic)
print(dic.get("rohsn"))