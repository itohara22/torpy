class BencodeEncoder:
    
    def __init__(self):
        pass

    def encode(self,data):
        res = bytes()

        if type(data) == bytes:
            res = res + self.encode_bytes(data)
        elif type(data) == str:
            res = res + self.encode_string(data)
        elif type(data) == dict:
            res = res + self.encode_dict(data)
        elif type(data) == int:
            res = res + self.encode_int(data)
        elif type(data) == list:
            res = res + self.encode_list(data)
        else:
            print("something fishy")
            exit(1)

        return res

    
    def encode_bytes(self,data):
        length = str(len(data)).encode() # need to encode the str
        res = length + b":" + data
        return res


    def encode_string(self, data):
        length = str(len(data)).encode() # need to encode the str
        res = length + b":" + data.encode()
        return res


    def encode_int(self, data):
        res = "i" + str(data) + "e"
        return res.encode()


    def encode_list(self, data):
        res = b"l"

        for v in data:
            res = res + self.encode(v)
        res = res + b"e"
        return res


    def encode_dict(self, data):
        res = bytes(b"d")
        for k in data:
            res = res + self.encode_bytes(k)
            res = res + self.encode(data[k])
        res = res + b"e"
        return res

    
    def get_torrent_size(self, data):
        
        if data.get(b"length") is not None:
            return data[b"length"]
        
        if data.get(b"files") is not None:
            total = 0
            for f in data.get(b"files"):
                if f is None:
                    print("Broken torrent lenghts")
                    exit(1)
                length = f.get(b"length")
                if length is None:
                    print("Broken torrent lenghts")
                    exit(1)
                total += length
            return total















