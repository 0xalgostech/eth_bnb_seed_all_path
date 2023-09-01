from hdwallet import HDWallet
from hdwallet.symbols import ETH as eth
from lxml import html
import requests
import threading
from fake_useragent import UserAgent
from eth_account import Account
from mnemonic import Mnemonic

Account.enable_unaudited_hdwallet_features()
mnemo = Mnemonic("english")

def GetEthBal(addr):
    URL_REQ = f"https://ethereum.atomicwallet.io/address/{addr}"
    #ua = UserAgent(browsers=['chrome', 'firefox', 'edge', 'safari', 'opera'])
    ua = UserAgent()
    user_Mmdrza = ua.random
    headers = {"UserAgent": user_Mmdrza}
    SRC_CODE = html.fromstring(requests.get(URL_REQ, headers=headers).content)
    XPATCH = '/html/body/main/div/div/div[1]/h4/div/span'
    TREE_XP = SRC_CODE.xpath(XPATCH)
    BAL_VALUE = str(TREE_XP[0].text_content())
    return BAL_VALUE


def GetBnbBal(addr):
    url = f"https://api.bscscan.com/api?module=account&action=balance&address={addr}"
    #ua = UserAgent(browsers=['chrome', 'firefox', 'edge', 'safari', 'opera'])
    ua = UserAgent()
    user_Mmdrza = ua.random
    headers = {"UserAgent": user_Mmdrza}
    response = requests.get(url, headers=headers)
    data = response.json()

    if data['status'] == '1':
        return data['result']
    else:
        return '0'

# # 
# def getRandomMnemonic():
#     mnemonics = ""
#     for i in range(12):
#         random_idx = random.randint(0, 2047)
#         if i != 0:
#             mnemonics += (" ")
#         mnemonics += seeds[random_idx]
#     return mnemonics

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
        mne = mnemo.generate(strength=128)
        try:
            PrivatekeyList = getPrivateKeysFromMnemonic(mne)
            for idx, Privatekey in enumerate(PrivatekeyList):
                hd: HDWallet = HDWallet(symbol=eth)
                hd.from_private_key(private_key=Privatekey[2:])
                addr = hd.p2pkh_address()
                if index % 2 == 0:
                    balance = GetEthBal(addr)
                    iffer = "0 ETH"
                    if balance != iffer:
                        found += 1
                        with open('FoundValue.txt', 'a') as vf:
                            vf.write(f"Eth\n{addr}        Balance: {balance}\n{Privatekey}\nIndex:{idx}\n{mne}\n{'=' * 55}\n")
                            vf.close()
                    else:
                        print(f"E:{mne}\n{Privatekey}\n")
                else:
                    balance = GetBnbBal(addr)
                    iffer = "0"
                    if balance != iffer:
                        found += 1
                        with open('FoundValue.txt', 'a') as vf:
                            vf.write(f"BNB\n{addr}        Balance: {balance}\n{Privatekey}\nIndex:{idx}\n{mne}\n{'=' * 55}\n")
                            vf.close()
                    else:
                        print(f"B:{mne}\n{Privatekey}\n")
        except Exception as e:
            continue
    print(f"finished, {str(count)}")

if __name__ == '__main__':
    # for x in range(THREAD_COUNT):
    for x in range(600):
        thread_name = "Thread-{}".format(x + 1)
        mythread = threading.Thread(target=run, args=(thread_name, x + 1,))
        mythread.start()
