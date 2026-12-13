// src/firebase.js
// ─────────────────────────────────────────────────────────────────────────────
// Firebase initialisation — all values come from the .env file.
// Fill in client/.env with your Firebase project credentials first.
// ─────────────────────────────────────────────────────────────────────────────
import { initializeApp } from 'firebase/app';
import { getAuth, GoogleAuthProvider } from 'firebase/auth';
import { getFirestore } from 'firebase/firestore';

const firebaseConfig = {
  apiKey:            import.meta.env.VITE_FIREBASE_API_KEY || 'local-development-placeholder',
  authDomain:        import.meta.env.VITE_FIREBASE_AUTH_DOMAIN || 'localhost',
  projectId:         import.meta.env.VITE_FIREBASE_PROJECT_ID || 'local-project',
  storageBucket:     import.meta.env.VITE_FIREBASE_STORAGE_BUCKET || 'local-project.appspot.com',
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID || '000000000000',
  appId:             import.meta.env.VITE_FIREBASE_APP_ID || '1:000000000000:web:local',
};

const app = initializeApp(firebaseConfig);

export const auth = getAuth(app);
export const db   = getFirestore(app);

// Google provider with nice UX hints
export const googleProvider = new GoogleAuthProvider();
googleProvider.setCustomParameters({ prompt: 'select_account' });
