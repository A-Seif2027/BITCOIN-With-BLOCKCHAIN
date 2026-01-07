class Block:
    def __init__(self,block_number,block_headers,block_size,Transaction,totalTransaction):
        self.block_number=block_number
        self.block_headers=block_headers
        self.block_size=block_size
        self.Transaction=Transaction
        self.transaction_count=totalTransaction