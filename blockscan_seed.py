from hdwallet import HDWallet
from hdwallet.symbols import ETH as eth
from lxml import html
import requests
import threading
from fake_useragent import UserAgent
from eth_account import Account
from mnemonic import Mnemonic
import random

Account.enable_unaudited_hdwallet_features()
mnemo = Mnemonic("english")

def AddressHasValue(addr):
    URL_REQ = f"https://blockscan.com/address/{addr}"
    #ua = UserAgent(browsers=['chrome', 'firefox', 'edge', 'safari', 'opera'])
    ua = UserAgent()
    user_Mmdrza = ua.random
    headers = {"UserAgent": user_Mmdrza}
    res = requests.get(URL_REQ, headers=headers).content
    return res.find(b"did not match")
 
def getRandomMnemonic():
    random_entropy = random.getrandbits(128).to_bytes(16, 'big')
    return mnemo.to_mnemonic(random_entropy)

def getPrivateKeysFromMnemonic(mnemonics):
    private_key_list = []
    iterator = 0
    for x in range(5):
        account = Account.from_mnemonic(mnemonics, account_path=f"m/44'/60'/0'/0/{iterator}")
        iterator = iterator + 1
        private_key_list.append(account.key.hex())
    return private_key_list
def run(name, index):
    found = 0
    while True:
        # mne = mnemo.generate(strength=128)
        mne = getRandomMnemonic()
        try:
            PrivatekeyList = getPrivateKeysFromMnemonic(mne)
            for idx, Privatekey in enumerate(PrivatekeyList):
                hd: HDWallet = HDWallet(symbol=eth)
                hd.from_private_key(private_key=Privatekey[2:])
                addr = hd.p2pkh_address()
                balance = AddressHasValue(addr)
                if balance == -1:
                    found += 1
                    with open('FoundValue.txt', 'a') as vf:
                        vf.write(f"{addr}\n{Privatekey}\nIndex:{idx}\n{mne}\n{'=' * 55}\n")
                        vf.close()
                else:
                    print(f"{mne}\n{Privatekey}\n{addr}\n")
                    #print("A")
        except Exception as e:
            continue
    print(f"finished, {str(count)}")

if __name__ == '__main__':
    # for x in range(THREAD_COUNT):
    for x in range(600):
        thread_name = "Thread-{}".format(x + 1)
        mythread = threading.Thread(target=run, args=(thread_name, x + 1,))
        mythread.start()
