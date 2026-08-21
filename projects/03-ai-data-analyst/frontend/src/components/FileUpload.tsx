import React, { useState } from 'react';
import axios from 'axios';
import { UploadCloud, FileText, AlertCircle, CheckCircle2 } from 'lucide-react';

interface DatasetProfile {
  filename: string;
  rows: number;
  columns: string[];
  missing_values: Record<string, number>;
}

export const FileUpload: React.FC = () => {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [profile, setProfile] = useState<DatasetProfile | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setError(null);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a CSV file first.');
      return;
    }

    const formData = new FormData();
    formData.append('file', file);

    setLoading(true);
    setError(null);

    try {
      const response = await axios.post('http://127.0.0.1:8000/api/upload-csv', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      setProfile(response.data.profile);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to upload and profile dataset.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-xl shadow-md border border-gray-100 my-8">
      <h2 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
        <UploadCloud className="text-blue-600" /> AI Data Analyst Workspace
      </h2>

      <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center hover:border-blue-500 transition-colors">
        <input
          type="file"
          accept=".csv"
          onChange={handleFileChange}
          className="hidden"
          id="csv-upload"
        />
        <label htmlFor="csv-upload" className="cursor-pointer flex flex-col items-center">
          <FileText className="w-12 h-12 text-gray-400 mb-2" />
          <span className="text-sm font-medium text-gray-700">
            {file ? file.name : 'Click to select a CSV dataset'}
          </span>
          <span className="text-xs text-gray-500 mt-1">Supports tabular CSV formats</span>
        </label>
      </div>

      {file && (
        <button
          onClick={handleUpload}
          disabled={loading}
          className="w-full mt-4 bg-blue-600 text-white font-medium py-2 px-4 rounded-lg hover:bg-blue-700 transition-colors disabled:bg-blue-300"
        >
          {loading ? 'Profiling Dataset...' : 'Upload & Profile Dataset'}
        </button>
      )}

      {error && (
        <div className="mt-4 p-3 bg-red-50 border border-red-200 text-red-700 rounded-lg flex items-center gap-2 text-sm">
          <AlertCircle size={18} /> {error}
        </div>
      )}

      {profile && (
        <div className="mt-6 p-4 bg-green-50 border border-green-200 rounded-lg">
          <h3 className="font-semibold text-green-800 flex items-center gap-2 mb-2">
            <CheckCircle2 size={18} /> Profile Generated Successfully
          </h3>
          <ul className="text-sm text-green-700 space-y-1">
            <li><strong>File:</strong> {profile.filename}</li>
            <li><strong>Total Rows:</strong> {profile.rows.toLocaleString()}</li>
            <li><strong>Columns ({profile.columns.length}):</strong> {profile.columns.join(', ')}</li>
          </ul>
        </div>
      )}
    </div>
  );
};