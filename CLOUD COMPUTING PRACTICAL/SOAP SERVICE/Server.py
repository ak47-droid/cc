from wsgiref.simple_server import make_server
from spyne import Application, rpc, ServiceBase
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication # WsgiApplication, not WsgiServer

# Define your service and its functions
class Calculator(ServiceBase):
    @rpc(int, int, _returns=int)
    def add(self, a, b):
        return a + b

    @rpc(int, int, _returns=int)
    def sub(self, a, b):
        return a - b

    @rpc(int, int, _returns=int)
    def mul(self, a, b):
        return a * b

    @rpc(int, int, _returns=float)
    def div(self, a, b):
        return float(a) / b

# Wrap the service in a Spyne Application
application = Application(
    [Calculator],
    tns='http://tempuri.org/',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

# Start the server on port 10000
if __name__ == '__main__':
    wsgi_app = WsgiApplication(application)
    server = make_server('127.0.0.1', 10000, wsgi_app)
    print("SOAP Server is running on http://127.0.0.1:10000/")
    server.serve_forever()
