"use client";
import {getDocumentsList, getToken} from "@/lib/api";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";


interface Document {
    id: number;
    filename: string;
    file_size: number;
    status: string;
    uploaded_by: string;
    uploaded_at: string;
}


export default function DocumentsListPage() {

    const [documents, setDocuments]= useState<Document[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    const router = useRouter();
    
    useEffect(() => {
        if(!getToken()){
            router.push("/loginpage");
        }
    }, []);

    async function handleadd(){
        try{
            const result = await getDocumentsList();
            setDocuments(result)
            setLoading(false)
        }
        catch(error){
        console.error(error);
        setError("Failed to load documents");
        setLoading(false)
        }
    }

    useEffect(() =>{
        handleadd();
    }, []);

    if (loading) {
        return <p>Loading...</p>;
    }
    
    return(
            <div>
                {error && <p>{error}</p>}
                <h3>You have {documents.length} documents</h3>
                {documents.length === 0 && <p>No todos yet</p>}
                <table className="w-full text-sm">
                    <thead className="bg-gray-50 text-gray-500 text-xs uppercase">
                        <tr>
                        <th className="px-4 py-3 text-left">file_name</th>
                        <th className="px-4 py-3 text-left">file_size</th>
                        <th className="px-4 py-3 text-left">status</th>
                        <th className="px-4 py-3 text-left">uploaded_by</th>
                        <th className="px-4 py-3 text-left">uploaded_at</th>
                    </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100">
                        {documents.map(document => (
                            <tr key={document.id}>
                                <td className="px-4 py-3 max-w-xs truncate font-medium text-gray-700">
                                    {document.filename}
                                </td>
                                <td className="px-4 py-3 max-w-sm truncate text-gray-500">
                                    {document.file_size}
                                </td>
                                <td className="px-4 py-3 max-w-sm truncate text-gray-500">
                                    {document.status}
                                </td>
                                <td className="px-4 py-3 text-gray-500">
                                    {document.uploaded_by || "anonymous"}
                                </td>
                                <td className="px-4 py-3 text-gray-400 whitespace-nowrap">
                                    {new Date(document.uploaded_at).toLocaleString()}
                                </td>
                            </tr>
                        )

                        )}
                    <tr>
                    </tr>
                    </tbody>
                </table>
            </div>
        );

    




}

