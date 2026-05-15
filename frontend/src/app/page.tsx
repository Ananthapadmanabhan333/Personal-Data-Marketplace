import React from 'react';

export default function Home() {
  const dataAssets = [
    { id: 1, name: "Healthcare History", size: "2.4 MB", earnings: "$12.40", status: "Licensed" },
    { id: 2, name: "Fitness (Smartwatch)", size: "156 KB", earnings: "$5.20", status: "Active" },
    { id: 3, name: "Browsing Behavior", size: "45 MB", earnings: "$22.00", status: "Anonymized" },
  ];

  return (
    <main className="min-h-screen p-8 max-w-7xl mx-auto">
      {/* Header */}
      <header className="flex justify-between items-center mb-12 animate-fade-in">
        <div>
          <h1 className="text-4xl font-bold gradient-text">Sovereign-IQ</h1>
          <p className="text-gray-400 mt-2">Sovereign Intelligence Center • DID: did:siq:0x71C...4e3</p>
        </div>
        <div className="flex gap-4">
          <button className="glass px-6 py-2 hover:bg-white/5 transition-all">Vault Settings</button>
          <button className="bg-purple-600 px-6 py-2 rounded-xl hover:bg-purple-700 transition-all font-semibold neon-glow">
            Connect Wallet
          </button>
        </div>
      </header>

      {/* Hero Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
        <div className="glass p-6 animate-fade-in" style={{ animationDelay: '0.1s' }}>
          <h3 className="text-gray-400 text-sm mb-2">Total Earnings</h3>
          <p className="text-3xl font-bold">$142.80 <span className="text-sm text-green-400">+12%</span></p>
        </div>
        <div className="glass p-6 animate-fade-in" style={{ animationDelay: '0.2s' }}>
          <h3 className="text-gray-400 text-sm mb-2">Active Licenses</h3>
          <p className="text-3xl font-bold">14</p>
        </div>
        <div className="glass p-6 animate-fade-in" style={{ animationDelay: '0.3s' }}>
          <h3 className="text-gray-400 text-sm mb-2">Trust Score</h3>
          <p className="text-3xl font-bold text-purple-400">98.5</p>
        </div>
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Data Assets */}
        <div className="lg:col-span-2 glass p-8">
          <h2 className="text-2xl font-bold mb-6">Personal Data Vault</h2>
          <div className="space-y-4">
            {dataAssets.map((asset) => (
              <div key={asset.id} className="flex items-center justify-between p-4 bg-white/5 rounded-xl border border-white/10 hover:border-purple-500/50 transition-all group">
                <div className="flex items-center gap-4">
                  <div className="w-12 h-12 rounded-lg bg-gradient-to-br from-purple-500 to-blue-500 flex items-center justify-center">
                    <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                  </div>
                  <div>
                    <h4 className="font-semibold">{asset.name}</h4>
                    <p className="text-sm text-gray-400">{asset.size} • {asset.status}</p>
                  </div>
                </div>
                <div className="flex items-center gap-6">
                  <span className="text-green-400 font-mono">{asset.earnings}</span>
                  <button className="text-red-400 opacity-0 group-hover:opacity-100 transition-opacity hover:underline">Revoke</button>
                  <button className="bg-white/10 px-4 py-2 rounded-lg text-sm hover:bg-white/20">Manage</button>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Marketplace Preview */}
        <div className="glass p-8">
          <h2 className="text-2xl font-bold mb-6">Live Marketplace</h2>
          <div className="space-y-6">
            <div className="p-4 border-l-4 border-purple-500 bg-purple-500/10 rounded-r-xl">
              <h4 className="font-semibold text-purple-400">Genomics Research</h4>
              <p className="text-xs text-gray-300 mt-1">Seeking anonymized DNA metadata for hereditary study.</p>
              <div className="mt-3 flex justify-between items-center">
                <span className="text-sm font-bold">50 SIQ</span>
                <button className="text-xs bg-purple-600 px-3 py-1 rounded-md">Contribute</button>
              </div>
            </div>
            
            <div className="p-4 border-l-4 border-blue-500 bg-blue-500/10 rounded-r-xl opacity-60">
              <h4 className="font-semibold text-blue-400">Ad-Free Insights</h4>
              <p className="text-xs text-gray-300 mt-1">Behavioral modeling for premium UX research.</p>
              <div className="mt-3 flex justify-between items-center">
                <span className="text-sm font-bold">12 SIQ</span>
                <button className="text-xs bg-blue-600 px-3 py-1 rounded-md">View</button>
              </div>
            </div>
          </div>
          
          <button className="w-full mt-8 py-3 glass hover:bg-white/5 transition-all text-sm font-semibold">
            Explore All Requests
          </button>
        </div>
      </div>

      {/* Privacy Center Footer */}
      <footer className="mt-12 glass p-6 flex justify-between items-center bg-gradient-to-r from-purple-900/20 to-transparent">
        <div className="flex items-center gap-3">
          <div className="w-3 h-3 rounded-full bg-green-500 animate-pulse"></div>
          <span className="text-sm font-medium">Privacy Guard Active</span>
        </div>
        <p className="text-xs text-gray-500">Your data never leaves your vault. Only verified ZK-Insights are shared.</p>
      </footer>
    </main>
  );
}
