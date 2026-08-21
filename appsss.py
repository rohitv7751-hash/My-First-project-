from flask import Flask, render_template_string, request, redirect, url_for, session, jsonify
import os

app = Flask(__name__)
app.secret_key = 'rohit_super_secret_key_123'  # Session ke liye zaruri hai

# SQLite / Memory Storage (Demonstration ke liye)
USERS = {}

# Single-Page Complete HTML + Tailwind CSS + Glassmorphism UI

# Complete App with Direct UPI & No KYC Needed
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rohit's VIP Network</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-950 text-white min-h-screen font-sans">

    <!-- Navbar -->
    <nav class="p-6 max-w-5xl mx-auto flex justify-between items-center">
        <h1 class="text-2xl font-black text-indigo-400">Rohit's Club⚡</h1>
        <div>
            {% if session.get('user') %}
                <span class="mr-4 text-slate-300">👋 {{ session['user'] }}</span>
                <a href="/logout" class="px-4 py-2 bg-red-500/20 text-red-400 rounded-xl border border-red-500/30">Logout</a>
            {% else %}
                <a href="/auth" class="px-5 py-2.5 bg-indigo-600 rounded-xl font-bold">Login / Signup</a>
            {% endif %}
        </div>
    </nav>

    <!-- Main Content -->
    <main class="max-w-4xl mx-auto px-4 py-12 text-center">
        {% if session.get('user') %}
            <h2 class="text-4xl font-extrabold mb-3">Choose Your Dosti Level 🤝</h2>
            <p class="text-slate-400 mb-10">Select a plan and pay directly via PhonePe, GPay, Paytm, or UPI</p>

            <!-- Pricing Cards Grid -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                
                <!-- Plan 1: ₹2 -->
                <div class="bg-slate-900 border border-slate-800 p-6 rounded-3xl hover:border-indigo-500 transition-all">
                    <div class="text-indigo-400 font-bold mb-2">Basic Tier</div>
                    <h3 class="text-xl font-bold mb-1">Thodi Bahut Dosti 🤏</h3>
                    <div class="text-3xl font-black my-4">₹2</div>
                    <button onclick="openUPIPay(2, 'Thodi Bahut Dosti')" class="w-full py-3 bg-indigo-600 hover:bg-indigo-500 text-white font-bold rounded-xl">
                        Become Friend (₹2)
                    </button>
                </div>

                <!-- Plan 2: ₹5 -->
                <div class="bg-slate-900 border-2 border-indigo-500 p-6 rounded-3xl relative shadow-xl shadow-indigo-500/10">
                    <span class="absolute -top-3 left-1/2 -translate-x-1/2 bg-indigo-500 text-xs px-3 py-1 rounded-full font-bold">MOST POPULAR</span>
                    <div class="text-indigo-400 font-bold mb-2">Medium Tier</div>
                    <h3 class="text-xl font-bold mb-1">Medium Dosti 🤝</h3>
                    <div class="text-3xl font-black my-4">₹5</div>
                    <button onclick="openUPIPay(5, 'Medium Dosti')" class="w-full py-3 bg-gradient-to-r from-indigo-500 to-purple-600 hover:opacity-90 text-white font-bold rounded-xl">
                        Become Friend (₹5)
                    </button>
                </div>

                <!-- Plan 3: ₹10 -->
                <div class="bg-slate-900 border border-slate-800 p-6 rounded-3xl hover:border-pink-500 transition-all">
                    <div class="text-pink-400 font-bold mb-2">VIP Tier</div>
                    <h3 class="text-xl font-bold mb-1">Best Friend Dosti 👑</h3>
                    <div class="text-3xl font-black my-4">₹10</div>
                    <button onclick="openUPIPay(10, 'Best Friend Dosti')" class="w-full py-3 bg-pink-600 hover:bg-pink-500 text-white font-bold rounded-xl">
                        Become Bestie (₹10)
                    </button>
                </div>

            </div>
        {% else %}
            <div class="bg-slate-900 border border-slate-800 p-12 rounded-3xl">
                <h2 class="text-4xl font-extrabold mb-4">Welcome to Rohit's Club</h2>
                <p class="text-slate-400 mb-6">Pehle Login/Signup karein payment karne ke liye!</p>
                <a href="/auth" class="px-8 py-3 bg-indigo-600 font-bold rounded-xl inline-block">Get Started</a>
            </div>
        {% endif %}
    </main>

    <!-- Instant UPI Popup Script -->
    <script>
        function openUPIPay(amount, planName) {
            // Yaha apni asli UPI ID daal dena (jaise: 9876543210@paytm ya rohit@ybl)
            let myUpiId = "8103677569@ptyes"; 
            
            let modalHTML = `
                <div id="payModal" class="fixed inset-0 bg-black/80 backdrop-blur-md flex items-center justify-center p-4 z-50">
                    <div class="bg-slate-900 border border-slate-700 p-6 rounded-3xl max-w-sm w-full text-center shadow-2xl relative">
                        <button onclick="document.getElementById('payModal').remove()" class="absolute top-4 right-4 text-slate-400 hover:text-white font-bold">✕</button>
                        
                        <h3 class="text-xl font-bold text-white mb-1">Scan & Pay ₹` + amount + `</h3>
                        <p class="text-xs text-indigo-400 font-semibold mb-4">Plan: ` + planName + `</p>
                        
                        <!-- Auto Dynamic QR Generator -->
                        <div class="bg-white p-3 rounded-2xl inline-block mb-4 border-4 border-indigo-500">
                            <img src="https://api.qrserver.com/v1/create-qr-code/?size=180x180&data=upi://pay?pa=` + myUpiId + `&pn=Rohit%20VIP%20Club&am=` + amount + `&cu=INR" alt="UPI QR Code" class="w-44 h-44">
                        </div>
                        
                        <div class="text-xs text-slate-300 font-mono mb-4 bg-slate-800 py-2 rounded-xl border border-slate-700">
                            UPI ID: <span class="font-bold text-indigo-400">` + myUpiId + `</span>
                        </div>

                        <a href="upi://pay?pa=` + myUpiId + `&pn=Rohit%20VIP%20Club&am=` + amount + `&cu=INR" class="block w-full mb-2 py-3 bg-indigo-600 hover:bg-indigo-500 text-white font-bold rounded-xl transition-all">
                            Pay via UPI App (PhonePe/GPay) 📱
                        </a>

                        <button onclick="confirmPayment('` + planName + `')" class="w-full py-2.5 bg-green-500/20 text-green-400 border border-green-500/30 hover:bg-green-500 hover:text-white font-bold rounded-xl transition-all text-xs">
                            I Have Completed Payment ✅
                        </button>
                    </div>
                </div>
            `;
            document.body.insertAdjacentHTML('beforeend', modalHTML);
        }

        function confirmPayment(planName) {
            document.getElementById('payModal').remove();
            alert("🎉 Request Sent!\n\nBadhai ho! Payment verify hote hi aap official Rohit ke '" + planName + "' member ban jaoge! 🤝");
        }
    </script>
</body>
</html>
'''



# Auth Template HTML
AUTH_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Auth - Rohit's Club</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-950 text-white min-h-screen flex items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-800 p-8 rounded-3xl w-full max-w-md shadow-2xl">
        <h2 class="text-3xl font-black text-center mb-6 bg-gradient-to-r from-indigo-400 to-pink-500 bg-clip-text text-transparent">Join Rohit's Club</h2>
        
        {% if error %}
            <div class="bg-red-500/10 border border-red-500/30 text-red-400 p-3 rounded-xl mb-4 text-center text-sm">{{ error }}</div>
        {% endif %}

        <form action="/auth" method="POST" class="space-y-4">
            <div>
                <label class="block text-sm font-semibold text-slate-400 mb-1">Username</label>
                <input type="text" name="username" required class="w-full px-4 py-3 bg-slate-800 border border-slate-700 rounded-xl focus:outline-none focus:border-indigo-500 text-white">
            </div>
            <div>
                <label class="block text-sm font-semibold text-slate-400 mb-1">Password</label>
                <input type="password" name="password" required class="w-full px-4 py-3 bg-slate-800 border border-slate-700 rounded-xl focus:outline-none focus:border-indigo-500 text-white">
            </div>
            <div class="flex gap-4 pt-2">
                <button type="submit" name="action" value="login" class="flex-1 py-3 bg-indigo-600 hover:bg-indigo-500 rounded-xl font-bold shadow-lg shadow-indigo-500/30">Login</button>
                <button type="submit" name="action" value="signup" class="flex-1 py-3 bg-slate-800 hover:bg-slate-700 border border-slate-700 rounded-xl font-bold">Signup</button>
            </div>
        </form>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/auth', methods=['GET', 'POST'])
def auth():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        action = request.form.get('action')

        if action == 'signup':
            if username in USERS:
                error = 'Username pehle se exist karta hai!'
            else:
                USERS[username] = password
                session['user'] = username
                return redirect(url_for('home'))

        elif action == 'login':
            if USERS.get(username) == password:
                session['user'] = username
                return redirect(url_for('home'))
            else:
                error = 'Galat username ya password!'

    return render_template_string(AUTH_TEMPLATE, error=error)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
