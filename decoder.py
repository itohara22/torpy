class BencodeDecoder:

    def __init__(self,data: bytes):
        self._ptr = 0
        self._data = data
    
    def parse(self):
        curr_byte = self._data[self._ptr]
        # ord() gives the integer value of single character/ bytearr

        if curr_byte == ord("i"):
            return self.decode_integer()
        elif curr_byte==ord("l"):
            return self.decode_list()
        elif curr_byte == ord("d"):
            return self.decode_dict()
        elif ord("0") <= curr_byte <= ord("9"):
            return self.decode_string()
        else:
            print("invalid file")
            exit(1)


    def decode_integer(self):
        self._ptr += 1 # skip i
        # ex: i123e the output must be 123
        # to get the output we slice the data out
        # if we do [i] we get byte nums not real correct nums
        start = self._ptr

        while self._data[self._ptr] != ord("e"):
           self._ptr += 1
        
        res = int(self._data[start:self._ptr].decode()) # decode the bytes

        self._ptr += 1
        return res


    def decode_list(self):
        self._ptr += 1 # skip l
        res = []

        while self._data[self._ptr] != ord("e"):
            res.append(self.parse())
        
        self._ptr += 1 # skip last e
        return res

    
    def decode_string(self) -> bytes:
        start = self._ptr

        while self._data[self._ptr] >= ord("0") and self._data[self._ptr] <= ord("9"):
            self._ptr += 1
        
        if self._data[self._ptr] != ord(":"):
            print("invalid file")
            exit(1)

        # decode() will decode bytes to approprate value
        length = int(self._data[start :self._ptr].decode())
        self._ptr += 1 # skip colon
        res = self._data[self._ptr : self._ptr + length]
        self._ptr += length
        return res
    
    
    def decode_dict(self):
        self._ptr += 1 # skip d
        res = dict()

        while self._data[self._ptr] != ord("e"):
            key = self.decode_string()
            val = self.parse()
            res[key] = val

        self._ptr += 1
        return res


