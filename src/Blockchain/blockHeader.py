from Blockchain.utils.hash import hash


class BlockHeader:
    def __init__(self,prevBlockHash,merkleRoot,timestamp,difficultyTarget,Version):
        self.prevBlockHash= prevBlockHash
        self.merkleRoot= merkleRoot
        self.timestamp= timestamp
        self.difficultyTarget= difficultyTarget
        self.Version=Version
        self.blockHash= ""
        self.nonce=0
    
    def compute_hash(self):
        data = self.prevBlockHash + self.merkleRoot + str(self.timestamp) + str(self.difficultyTarget) + str(self.nonce)
        return hash(data)

    def mine(self):
        self.blockHash = self.compute_hash()
        while self.blockHash[0:4] != "0000":
            self.nonce += 1
            self.blockHash = self.compute_hash()
            
        print(f"Block mined! Nonce: {self.nonce}")

