
"use client";
import {loginUser, LoginRequest, saveToken, registerpage} from "@/lib/api";
import{useState} from "react";
import { useRouter } from "next/navigation";


export default function Loginpage(){

    const[tab,setTab] = useState<"loginpage" | "register">("loginpage");

    return(
        // Replace your outer div in Loginpage:
        <div className="min-h-screen bg-gray-50 flex items-center justify-center">
            <div className="w-full max-w-md bg-white border border-gray-200 rounded-2xl p-8 shadow-sm">
                <h1 className="text-xl font-semibold text-gray-800 text-center mb-6">⚖️ LegalMind AI</h1>
                
                {/* Tab buttons */}
                <div className="flex border border-gray-200 rounded-lg overflow-hidden mb-6">
                    <button 
                        onClick={() => setTab("loginpage")}
                        className={`flex-1 py-2 text-sm font-medium transition ${tab === "loginpage" ? "bg-gray-900 text-white" : "bg-white text-gray-500"}`}>
                        Sign in
                    </button>
                    <button 
                        onClick={() => setTab("register")}
                        className={`flex-1 py-2 text-sm font-medium transition ${tab === "register" ? "bg-gray-900 text-white" : "bg-white text-gray-500"}`}>
                        Register
                    </button>
                </div>

                {tab === "loginpage" && <Loginform />}
                {tab === "register" && <Registerform onSuccess={() => setTab("loginpage")} />}
            </div>
        </div>
    );    
}
function Loginform(){

    const [email,setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const router = useRouter();


    async function handleLogin() {
        try {
            const login : LoginRequest ={
                emailId : email,
                password : password

            };
            const response = await loginUser(login);
            saveToken(response.access_token);
            router.push("/");
        }catch{
            setError("Invalid Username or Password");
        }

    }

    return(
    <div>
        <h2 style={{color:"black"}}>Sign In</h2>
        {error && <p style={{color:"red"}}>{error}</p>}
        <label style={{color:"black"}}>Email</label>
        <input className="w-full border border-gray-900 rounded-lg px-3 py-2 text-sm mt-1 mb-10 outline-none focus:border-gray-400 text-gray-900 bg-white"
        type="text" placeholder="Enter the email id" value={email} onChange={(e) => setEmail(e.target.value)}/>
        <label style={{color:"black"}}>Password</label>
        <input className="w-full border border-gray-900 rounded-lg px-3 py-2 text-sm mt-1 mb-3 outline-none focus:border-gray-400 text-gray-900 bg-white"
        type="password" placeholder="Enter the password" value={password} onChange={(e) => setPassword(e.target.value)}/>
        <button className="w-full bg-gray-900 text-white py-2 rounded-lg text-sm font-medium mt-2 hover:bg-gray-700 transition"
        onClick={handleLogin}>Login</button>
    </div>
    );
    
}
function Registerform({onSuccess} : {onSuccess: () => void}){

    const[name, setName] = useState("");
    const[emailId, setEmailId] = useState("");
    const[password, setPassword] = useState("");
    const[role, setRole] = useState("user");
    const[error, setError] = useState("");

    async function handleRegister() {
        try {
            const response = await registerpage({name,emailId,password,role});
            onSuccess();

        }catch{            
            setError("sometime went wrong");
        }
    }

    return(
        <div>
            {error && <p style={{color:"red"}}>{error}</p>}
            <label style={{color:"black"}}>Name</label>
            <input className="w-full border border-gray-200 rounded-lg px-3 py-2 text-sm mt-1 mb-3 outline-none focus:border-gray-400 text-gray-900 bg-white"
            type="text" value={name} onChange={(e) => setName(e.target.value)}/>
            <label style={{color:"black"}}>EmailID</label>
            <input className="w-full border border-gray-200 rounded-lg px-3 py-2 text-sm mt-1 mb-3 outline-none focus:border-gray-400 text-gray-900 bg-white"
            type="text" value={emailId} onChange={(e) => setEmailId(e.target.value)}/>
            <label style={{color:"black"}}>Password</label>
            <input className="w-full border border-gray-200 rounded-lg px-3 py-2 text-sm mt-1 mb-3 outline-none focus:border-gray-400 text-gray-900 bg-white"
            type="text" value={password} onChange={(e) => setPassword(e.target.value)}/>
            <label style={{color:"black"}}>Role</label>
            <select className="w-full border border-gray-200 rounded-lg px-3 py-2 text-sm mt-1 mb-3 outline-none focus:border-gray-400 text-gray-900 bg-white"
            value={role} onChange={(e) => setRole(e.target.value)}>
                <option value="user">User</option>
                <option value="admin">Admin</option>
            </select>
            <button className="w-full bg-gray-900 text-white py-2 rounded-lg text-sm font-medium mt-2 hover:bg-gray-700 transition"
            onClick={handleRegister}>Register</button>
        </div>
    );

}

