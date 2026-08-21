import React, { useState } from 'react';
import axios from 'axios';
import { MessageSquare, Send, Sparkles } from 'lucide-react';

interface QueryResponse {
  question: string;
  answer: string;
}

export const DataQuery: React.FC = () => {
  const [question, setQuestion] = useState('');
  const [history, setHistory] = useState<QueryResponse[]>([]);
  const [loading, setLoading] = useState(false);

  const handleQuery = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!question.trim()) return;

    const currentQ = question;
    setQuestion('');
    setLoading(true);

    try {
      const res = await axios.post('http://127.0.0.1:8000/api/query-data', { question: currentQ });
      setHistory((prev) => [{ question: currentQ, answer: res.data.answer }, ...prev]);
    } catch (err: any) {
      setHistory((prev) => [{ question: currentQ, answer: err.response?.data?.detail || 'Error executing query.' }, ...prev]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-xl shadow-md border border-gray-100 my-8">
      <h2 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
        <MessageSquare className="text-blue-600" /> Ask Your Data (AI Assistant)
      </h2>

      <form onSubmit={handleQuery} className="flex gap-2 mb-6">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="e.g., What is the total revenue? Or What are the top products?"
          className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500 text-sm"
        />
        <button
          type="submit"
          disabled={loading}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors flex items-center gap-1 disabled:bg-blue-300 text-sm font-medium"
        >
          <Sparkles size={16} /> {loading ? 'Analyzing...' : 'Ask AI'}
        </button>
      </form>

      <div className="space-y-4">
        {history.map((item, idx) => (
          <div key={idx} className="p-4 bg-gray-50 rounded-lg border border-gray-100 text-sm">
            <p className="font-semibold text-gray-900 flex items-center gap-1 mb-1">
              Q: {item.question}
            </p>
            <p className="text-gray-700 pl-4 border-l-2 border-blue-500">
              {item.answer}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
};