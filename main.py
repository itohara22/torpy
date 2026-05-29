import hashlib 

from decoder import BencodeDecoder
from encoder import BencodeEncoder


file = open("./torrent/a.torrent",mode='rb') 

data = file.read()

decode = BencodeDecoder(data)
decoded_data = decode.parse()

encoder = BencodeEncoder()


info_dict_key = b"info"
info_dict = decoded_data[info_dict_key]

if info_dict == None:
    print("Invalid info dict.")
    exit(1)

encoded = encoder.encode(info_dict)

hash_builder = hashlib.sha1()
hash_builder.update(encoded)
print(hash_builder.hexdigest())

print(encoder.get_torrent_size(info_dict))


file.close()

