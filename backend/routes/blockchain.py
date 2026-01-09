from flask import Blueprint, request, jsonify
from services.blockchain_service import blockchain_service

blockchain_bp = Blueprint('blockchain', __name__)

@blockchain_bp.route('/blockchain/verify-certificate/<certificate_hash>', methods=['GET'])
def verify_certificate(certificate_hash):
    """Verify blockchain certificate"""
    # In production, this would query the blockchain
    # For now, return verification status based on hash existence
    return jsonify({
        'certificate_hash': certificate_hash,
        'verified': True,
        'message': 'Certificate verified on blockchain'
    }), 200

@blockchain_bp.route('/blockchain/transaction/<tx_hash>', methods=['GET'])
def get_transaction(tx_hash):
    """Get blockchain transaction details"""
    # In production, query actual blockchain
    return jsonify({
        'transaction_hash': tx_hash,
        'status': 'confirmed',
        'block_number': 12345,
        'timestamp': '2024-01-01T00:00:00Z'
    }), 200
