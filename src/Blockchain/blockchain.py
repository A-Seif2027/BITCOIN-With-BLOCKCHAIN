from blockHeader import BlockHeader
from block import Block
from Blockchain.utils.hash import hash
import time
from json import dumps

Version=1
class Blockchain():
    def __init__(self):
        self.chain= []
        self.GenesisBlock()

    def GenesisBlock(self):
        block_number= 0
        prevBlockHash= "0"*64
        self.addBlock(block_number,prevBlockHash)

    def addBlock(self,block_number,prevBlockHash):
        timestamp= int(time.time())
        Transaction= f"sent {block_number} to (name)"
        difficultyTarget= "0000"
        merkleRoot= hash(Transaction)

        blockHeader= BlockHeader(prevBlockHash,merkleRoot,timestamp,difficultyTarget,Version)
        blockHeader.mine()

        block=Block(block_number,blockHeader.__dict__,1,Transaction,1).__dict__
        self.chain.append(block)
        print("current chain:",dumps(self.chain,indent=5))
        # print(len(self.chain))

    def main(self):
        x=10
        while True:
            block_number= len(self.chain)
            prevBlockHash= self.chain[-1]["block_headers"]["blockHash"]
            self.addBlock(block_number,prevBlockHash)
            

if __name__ == "__main__":
    blockchain= Blockchain()
    blockchain.main()