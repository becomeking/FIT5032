import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";
import { getAuth } from "firebase/auth";
import { getFunctions } from "firebase/functions";

const firebaseConfig = {
  apiKey: "AIzaSyBxkJqLylLLLXK66dAuBq5xj-wVzIY4lYM",
  authDomain: "fit5032-670a9.firebaseapp.com",
  projectId: "fit5032-670a9",
  storageBucket: "fit5032-670a9.firebasestorage.app",
  messagingSenderId: "199642894239",
  appId: "1:199642894239:web:639e82ae26a285ac19f7aa"
};

const app = initializeApp(firebaseConfig);

export const db = getFirestore(app);
export const auth = getAuth(app);
export const functions = getFunctions(app);

export default app;
