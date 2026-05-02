import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { 
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend,
  BarChart, Bar, Cell, PieChart, Pie
} from 'recharts';
import { 
  TrendingUp, Users, DollarSign, Map, 
  AlertCircle, Loader2, Search, ArrowUpDown 
} from 'lucide-react';

const API_BASE = "http://localhost:8000/api";

const Dashboard = () => {
  // --- State Management ---
  const [data, setData] = useState({
    revenue: [],
    topCustomers: [],
    categories: [],
    regions: []
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [sortConfig, setSortConfig] = useState({ key: 'total_spend', direction: 'desc' });
  const [dateRange, setDateRange] = useState({ start: '', end: '' });

  // --- Data Fetching ---
  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [revRes, custRes, catRes, regRes] = await Promise.all([
          axios.get(`${API_BASE}/revenue`),
          axios.get(`${API_BASE}/top-customers`),
          axios.get(`${API_BASE}/categories`),
          axios.get(`${API_BASE}/regions`)
        ]);

        setData({
          revenue: revRes.data,
          topCustomers: custRes.data,
          categories: catRes.data,
          regions: regRes.data
        });
        setError(null);
      } catch (err) {
        console.error("Fetch error:", err);
        setError("Failed to load dashboard data. Ensure backend is running.");
      } finally {
        setLoading(false);
      }
    };

  }, []);

  // --- Helper Functions ---
  const handleSort = (key) => {
    let direction = 'desc';
    if (sortConfig.key === key && sortConfig.direction === 'desc') {
      direction = 'asc';
    }
    setSortConfig({ key, direction });
  };

  const sortedCustomers = [...data.topCustomers]
    .filter(c => c.name.toLowerCase().includes(searchTerm.toLowerCase()))
    .sort((a, b) => {
      if (a[sortConfig.key] < b[sortConfig.key]) return sortConfig.direction === 'asc' ? -1 : 1;
      if (a[sortConfig.key] > b[sortConfig.key]) return sortConfig.direction === 'asc' ? 1 : -1;
      return 0;
    });

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-screen w-full bg-slate-900 text-white">
        <Loader2 className="w-12 h-12 animate-spin text-blue-500 mb-4" />
        <p className="text-xl font-medium">Loading Analytics...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex flex-col items-center justify-center min-h-screen w-full bg-slate-900 text-white p-4">
        <AlertCircle className="w-16 h-16 text-red-500 mb-4" />
        <h2 className="text-2xl font-bold mb-2">Error</h2>
        <p className="text-slate-400 text-center max-w-md">{error}</p>
        <button 
          onClick={() => window.location.reload()}
          className="mt-6 px-6 py-2 bg-blue-600 hover:bg-blue-700 rounded-lg transition-colors"
        >
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="min-h-screen w-full bg-slate-950 text-slate-100 p-4 md:p-8">
      {/* Header */}
      <div className="max-w-7xl mx-auto mb-8">
        <h1 className="text-4xl font-extrabold bg-gradient-to-r from-blue-400 to-indigo-500 bg-clip-text text-transparent">
          Data Insights Dashboard
        </h1>
        <p className="text-slate-400 mt-2">Real-time performance analytics and customer trends.</p>
      </div>

      {/* KPI Cards */}
      <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-blue-500/10 rounded-xl"><DollarSign className="text-blue-500" /></div>
            <span className="text-xs font-bold text-emerald-400">+12.5%</span>
          </div>
          <h3 className="text-slate-400 text-sm font-medium">Total Revenue</h3>
          <p className="text-2xl font-bold mt-1">${data.revenue.reduce((acc, curr) => acc + curr.total_revenue, 0).toLocaleString()}</p>
        </div>
        <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-indigo-500/10 rounded-xl"><Users className="text-indigo-500" /></div>
            <span className="text-xs font-bold text-emerald-400">+5.2%</span>
          </div>
          <h3 className="text-slate-400 text-sm font-medium">Total Customers</h3>
          <p className="text-2xl font-bold mt-1">{data.topCustomers.length}</p>
        </div>
        <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-purple-500/10 rounded-xl"><TrendingUp className="text-purple-500" /></div>
            <span className="text-xs font-bold text-red-400">-2.1%</span>
          </div>
          <h3 className="text-slate-400 text-sm font-medium">Avg Order Value</h3>
          <p className="text-2xl font-bold mt-1">$420</p>
        </div>
        <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-pink-500/10 rounded-xl"><Map className="text-pink-500" /></div>
            <span className="text-xs font-bold text-slate-400">Global</span>
          </div>
          <h3 className="text-slate-400 text-sm font-medium">Regions Active</h3>
          <p className="text-2xl font-bold mt-1">{data.regions.length}</p>
        </div>
      </div>

      <div className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
        {/* Revenue Trend */}
        <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl h-[450px]">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-xl font-bold">Revenue Trend</h2>
            <div className="flex gap-2">
              <input 
                type="month" 
                className="bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs"
                onChange={(e) => setDateRange(prev => ({ ...prev, start: e.target.value }))}
              />
              <span className="text-slate-600">-</span>
              <input 
                type="month" 
                className="bg-slate-950 border border-slate-800 rounded px-2 py-1 text-xs"
                onChange={(e) => setDateRange(prev => ({ ...prev, end: e.target.value }))}
              />
            </div>
          </div>
          <ResponsiveContainer width="100%" height="80%">
            <LineChart data={data.revenue.filter(r => {
              if (dateRange.start && r.order_year_month < dateRange.start) return false;
              if (dateRange.end && r.order_year_month > dateRange.end) return false;
              return true;
            })}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
              <XAxis dataKey="order_year_month" stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} />
              <YAxis stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} tickFormatter={(val) => `$${val}`} />
              <Tooltip 
                contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '12px' }}
                itemStyle={{ color: '#60a5fa' }}
              />
              <Line type="monotone" dataKey="total_revenue" stroke="#3b82f6" strokeWidth={3} dot={{ r: 4, fill: '#3b82f6' }} activeDot={{ r: 6 }} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Category Performance */}
        <div className="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl h-[400px]">
          <h2 className="text-xl font-bold mb-6">Revenue by Category</h2>
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data.categories}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
              <XAxis dataKey="category" stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} />
              <YAxis stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} />
              <Tooltip 
                contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '12px' }}
              />
              <Bar dataKey="total_revenue" fill="#6366f1" radius={[6, 6, 0, 0]}>
                {data.categories.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={index % 2 === 0 ? '#6366f1' : '#a855f7'} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Top Customers Table */}
      <div className="max-w-7xl mx-auto bg-slate-900/50 border border-slate-800 rounded-2xl overflow-hidden mb-8">
        <div className="p-6 border-b border-slate-800 flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
          <h2 className="text-xl font-bold">Top Customers</h2>
          <div className="relative w-full md:w-64">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-500" />
            <input 
              type="text" 
              placeholder="Search customers..." 
              className="w-full bg-slate-950 border border-slate-800 rounded-lg py-2 pl-10 pr-4 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500/50"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead>
              <tr className="bg-slate-800/30 text-slate-400 font-medium">
                <th className="p-4 cursor-pointer hover:text-white" onClick={() => handleSort('name')}>
                  <div className="flex items-center gap-2">Name <ArrowUpDown className="w-3 h-3"/></div>
                </th>
                <th className="p-4 cursor-pointer hover:text-white" onClick={() => handleSort('region')}>
                  <div className="flex items-center gap-2">Region <ArrowUpDown className="w-3 h-3"/></div>
                </th>
                <th className="p-4 cursor-pointer hover:text-white text-right" onClick={() => handleSort('total_spend')}>
                  <div className="flex items-center justify-end gap-2">Total Spend <ArrowUpDown className="w-3 h-3"/></div>
                </th>
                <th className="p-4">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800">
              {sortedCustomers.map((customer, idx) => (
                <tr key={idx} className="hover:bg-slate-800/20 transition-colors">
                  <td className="p-4 font-medium text-blue-400">{customer.name}</td>
                  <td className="p-4 text-slate-300">{customer.region}</td>
                  <td className="p-4 text-right font-semibold">${customer.total_spend.toLocaleString()}</td>
                  <td className="p-4">
                    <span className={`px-2 py-1 rounded-full text-[10px] font-bold uppercase tracking-wider ${
                      customer.churned 
                        ? 'bg-red-500/10 text-red-500 border border-red-500/20' 
                        : 'bg-emerald-500/10 text-emerald-500 border border-emerald-500/20'
                    }`}>
                      {customer.churned ? 'Churned' : 'Active'}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Regional KPI Grid */}
      <div className="max-w-7xl mx-auto">
        <h2 className="text-xl font-bold mb-6">Regional Performance</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {data.regions.map((region, idx) => (
            <div key={idx} className="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
              <h3 className="text-lg font-bold text-indigo-400 mb-4">{region.region}</h3>
              <div className="space-y-3">
                <div className="flex justify-between text-sm">
                  <span className="text-slate-400">Customers</span>
                  <span className="font-medium">{region.customer_count}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-slate-400">Total Revenue</span>
                  <span className="font-medium font-mono">${region.total_revenue.toLocaleString()}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-slate-400">Avg per Cust</span>
                  <span className="font-medium">${region.avg_revenue_per_customer.toFixed(2)}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
