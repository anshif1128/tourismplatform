from web3 import Web3
from config import Config
from datetime import datetime
import hashlib
import json

class BlockchainService:
    def __init__(self):
        self.rpc_url = Config.BLOCKCHAIN_RPC_URL
        self.web3 = Web3(Web3.HTTPProvider(self.rpc_url)) if self.rpc_url else None
        self.private_key = Config.BLOCKCHAIN_PRIVATE_KEY
        
    def verify_guide(self, guide_id, guide_info):
        """Create blockchain certificate for guide verification"""
        if not self.web3:
            # Mock verification for development
            return self._mock_hash(f"guide_{guide_id}")
        
        try:
            # Create certificate data
            cert_data = {
                'guide_id': guide_id,
                'name': guide_info.get('name'),
                'verified_at': str(datetime.utcnow()),
                'status': 'verified'
            }
            
            # Hash the certificate
            cert_hash = self._create_hash(json.dumps(cert_data))
            
            # In production, this would create a smart contract transaction
            # For now, return the hash as certificate
            return cert_hash
            
        except Exception as e:
            print(f"Blockchain verification error: {e}")
            return self._mock_hash(f"guide_{guide_id}")
    
    def verify_vendor(self, vendor_id, vendor_info):
        """Create blockchain certificate for vendor verification"""
        if not self.web3:
            return self._mock_hash(f"vendor_{vendor_id}")
        
        try:
            cert_data = {
                'vendor_id': vendor_id,
                'business_name': vendor_info.get('business_name'),
                'verified_at': str(datetime.utcnow()),
                'status': 'verified'
            }
            
            cert_hash = self._create_hash(json.dumps(cert_data))
            return cert_hash
            
        except Exception as e:
            print(f"Blockchain verification error: {e}")
            return self._mock_hash(f"vendor_{vendor_id}")
    
    def create_transaction(self, booking_id, amount, from_address, to_address):
        """Create blockchain transaction for booking payment"""
        if not self.web3:
            return self._mock_hash(f"transaction_{booking_id}")
        
        try:
            # In production, this would create an actual blockchain transaction
            # For now, return a mock transaction hash
            tx_data = {
                'booking_id': booking_id,
                'amount': amount,
                'from': from_address,
                'to': to_address,
                'timestamp': str(datetime.utcnow())
            }
            
            tx_hash = self._create_hash(json.dumps(tx_data))
            return tx_hash
            
        except Exception as e:
            print(f"Blockchain transaction error: {e}")
            return self._mock_hash(f"transaction_{booking_id}")
    
    def _create_hash(self, data):
        """Create SHA256 hash of data"""
        return hashlib.sha256(data.encode()).hexdigest()
    
    def _mock_hash(self, identifier):
        """Generate mock hash for development"""
        return self._create_hash(f"mock_{identifier}_{datetime.utcnow()}")

blockchain_service = BlockchainService()
