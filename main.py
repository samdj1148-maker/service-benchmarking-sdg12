import hashlib
import json
import time
from datetime import datetime

class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        """Calculate SHA-256 hash of the block"""
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty=2):
        """Simple proof-of-work: find hash starting with 'difficulty' zeros"""
        target = '0' * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        return self.hash
    
    def to_dict(self):
        """Convert block to dictionary for JSON serialization"""
        return {
            'index': self.index,
            'timestamp': self.timestamp,
            'data': self.data,
            'previous_hash': self.previous_hash,
            'nonce': self.nonce,
            'hash': self.hash
        }

class Blockchain:
    def __init__(self, difficulty=2):
        self.chain = []
        self.difficulty = difficulty
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the chain"""
        genesis_block = Block(0, str(datetime.now()), "SDG 12 Service Benchmarking - Genesis Block", "0")
        genesis_block.mine_block(self.difficulty)
        self.chain.append(genesis_block)
    
    def get_latest_block(self):
        """Get the most recent block"""
        return self.chain[-1]
    
    def add_block(self, data):
        """Add a new block with the given data"""
        previous_block = self.get_latest_block()
        new_index = previous_block.index + 1
        new_timestamp = str(datetime.now())
        new_block = Block(new_index, new_timestamp, data, previous_block.hash)
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        return new_block
    
    def is_chain_valid(self):
        """Verify the integrity of the blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check if current block's hash is correct
            if current_block.hash != current_block.calculate_hash():
                return False
            
            # Check if previous hash matches
            if current_block.previous_hash != previous_block.hash:
                return False
        
        return True
    
    def to_json(self):
        """Convert blockchain to JSON format"""
        return json.dumps([block.to_dict() for block in self.chain], indent=2)

def main():
    print("=" * 60)
    print("SDG 12 Service Benchmarking - Blockchain")
    print("=" * 60)
    
    # Initialize blockchain
    blockchain = Blockchain(difficulty=2)
    print(f"\nGenesis block created with hash: {blockchain.chain[0].hash}")
    
    # Read benchmarking data from input.txt
    try:
        with open('input.txt', 'r') as file:
            messages = file.readlines()
    except FileNotFoundError:
        print("Error: input.txt not found!")
        return
    
    # Process each benchmark entry
    print(f"\nReading {len(messages)} benchmark entry(ies) from input.txt...\n")
    
    for i, message in enumerate(messages, 1):
        message = message.strip()
        if message:  # Only process non-empty lines
            print(f"Adding block {i}: '{message}'")
            block = blockchain.add_block(message)
            print(f" → Mined with nonce: {block.nonce}")
            print(f" → Block hash: {block.hash}")
    
    # Verify blockchain integrity
    print(f"\nBlockchain validation: {'VALID' if blockchain.is_chain_valid() else 'INVALID'}")
    
    # Save blockchain to output.txt
    try:
        with open('output.txt', 'w') as file:
            file.write("=" * 60 + "\n")
            file.write("SDG 12 SERVICE BENCHMARKING - COMPLETE CHAIN\n")
            file.write("=" * 60 + "\n\n")
            
            for block in blockchain.chain:
                file.write(f"Block #{block.index}\n")
                file.write(f"  Timestamp: {block.timestamp}\n")
                file.write(f"  Data: {block.data}\n")
                file.write(f"  Previous Hash: {block.previous_hash}\n")
                file.write(f"  Nonce: {block.nonce}\n")
                file.write(f"  Hash: {block.hash}\n")
                file.write("-" * 60 + "\n\n")
            
            file.write(f"\nTotal Blocks: {len(blockchain.chain)}\n")
            file.write(f"Blockchain Valid: {blockchain.is_chain_valid()}\n\n")
            
            file.write("=" * 60 + "\n")
            file.write("JSON REPRESENTATION\n")
            file.write("=" * 60 + "\n\n")
            file.write(blockchain.to_json())
        
        print(f"\n✓ Blockchain saved to output.txt")
        print(f"✓ Total blocks in chain: {len(blockchain.chain)}")
        
    except Exception as e:
        print(f"Error writing to output.txt: {e}")
    
    print("\n" + "=" * 60)
    print("Process complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
