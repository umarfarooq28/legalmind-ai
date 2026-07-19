import DocumentsListPage from "@/components/GettingDocuments";


export default function documentList(){
    return(
        <div className="min-h-screen bg-gray-50 py-10">
            <div className="max-w-5xl mx-auto">
                <h1 className="text-2xl font-bold text-gray-800 mb-2 px-6">🛡️ List of Documents</h1>
                <p className="text-sm text-gray-400 mb-6 px-6">Docments history and status</p>
                <DocumentsListPage/>
            </div>
        </div>


    );
}