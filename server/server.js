const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
const dotenv = require('dotenv');

dotenv.config();

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// Database Connection
const startDatabase = async () => {
    if (process.env.MONGO_URI) {
        await mongoose.connect(process.env.MONGO_URI);
        console.log('MongoDB Connected');
        return;
    }

    const { MongoMemoryServer } = require('mongodb-memory-server');
    const memoryServer = await MongoMemoryServer.create();
    await mongoose.connect(memoryServer.getUri());
    console.log('Embedded MongoDB Connected');
};

startDatabase().catch(err => console.error('MongoDB Connection Error:', err));

// Routes
app.get('/', (req, res) => {
    res.send('API is running...');
});

// Import Routes
const authRoutes = require('./routes/auth');
app.use('/api/auth', authRoutes);

// Gemini AI Chatbot Proxy
app.post('/api/chat', async (req, res) => {
    try {
        const { messages } = req.body;
        const apiKey = process.env.GEMINI_API_KEY;

        if (!apiKey) {
            return res.status(503).json({ reply: 'AI chat is not configured on this server.' });
        }

        if (!Array.isArray(messages) || messages.length === 0) {
            return res.status(400).json({ reply: 'A valid message is required.' });
        }

        const systemInstruction = `You are SmartPick AI Assistant, a concise and friendly shopping assistant. Help only with product discovery, price comparison, features, reviews, and shopping decisions for smartphones, laptops, audio products, watches, gaming products, and footwear. Mention Amazon, Flipkart, Croma, and Meesho when comparing prices. Politely decline unrelated requests and keep answers to 2-4 sentences unless the user requests detail.`;

        const contents = messages
            .filter(message => message.role === 'user' || message.role === 'assistant')
            .map(message => ({
                role: message.role === 'assistant' ? 'model' : 'user',
                parts: [{ text: String(message.content || '') }]
            }))
            .filter(message => message.parts[0].text.trim());

        const endpoint = `https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=${encodeURIComponent(apiKey)}`;
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                systemInstruction: { parts: [{ text: systemInstruction }] },
                contents,
                generationConfig: { temperature: 0.7, maxOutputTokens: 500 }
            })
        });

        const data = await response.json();
        if (!response.ok) {
            console.error('Gemini API Error:', data);
            return res.status(response.status).json({ reply: 'Gemini could not process the request right now.' });
        }

        const reply = data.candidates?.[0]?.content?.parts?.map(part => part.text || '').join('').trim();
        return res.json({ reply: reply || "I'm sorry, I couldn't generate a response. Please try again." });
    } catch (error) {
        console.error('Gemini AI Error:', error);
        return res.status(500).json({ reply: 'Something went wrong. Please try again later.' });
    }
});

app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
