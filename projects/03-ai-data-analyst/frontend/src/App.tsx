import { FileUpload } from './components/FileUpload';
import { DataQuery } from './components/DataQuery';

function App() {
  return (
    <div className="min-h-screen bg-gray-50 py-10 px-4">
      <header className="text-center mb-8">
        <h1 className="text-3xl font-extrabold text-gray-900">AI Data Analyst & BI Suite</h1>
        <p className="text-gray-600 mt-1">Upload datasets, automate profiling, and query data using AI.</p>
      </header>
      <main>
        <FileUpload />
        <DataQuery />
      </main>
    </div>
  );
}

export default App;