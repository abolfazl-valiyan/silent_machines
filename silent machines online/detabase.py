import firebase_admin
from firebase_admin import credentials, firestore


def IntitialzeDatabase():

    if not firebase_admin._apps:

        cred_path = "cert.json"
        cred = credentials.Certificate(cred_path)

        firebase_admin.initialize_app(cred)

    db = firestore.client()
    return db
