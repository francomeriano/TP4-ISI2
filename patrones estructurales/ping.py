class Ping:
    def execute(self, ip):
        if not ip.startswith("192."):
            print("IP no permitida")
            return
        self._hacer_ping(ip)

    def executefree(self, ip):
        self._hacer_ping(ip)

    def _hacer_ping(self, destino):
        for i in range(10):
            print(f"Ping {i+1} a {destino}")


class PingProxy:
    def __init__(self):
        self.ping = Ping()

    def execute(self, ip):
        if ip == "192.168.0.254":
            self.ping.executefree("www.google.com")
        else:
            self.ping.execute(ip)


# TEST
print("=== PROXY ===")
proxy = PingProxy()
proxy.execute("192.168.0.1")
proxy.execute("10.0.0.1")
proxy.execute("192.168.0.254")