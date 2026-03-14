from zeep import Client
client = Client('http://127.0.0.1:10000/?wsdl')
result_add = client.service.add(10,20)
result_sub = client.service.sub(10,20)
result_mul = client.service.mul(10,20)
result_div = client.service.div(10,20)

print(result_add)
print(result_sub)
print(result_mul)
print(result_div)