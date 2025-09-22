const express = require('express');
const axios = require('axios');
const app = express();
app.use(express.json());

app.post('/get-prediction', async (req, res) => {
    try {
        const response = await axios.post('http://localhost:5000/predict', {
            input: req.body.input
        });
        res.json(response.data);
    } catch (error) {
        res.status(500).send('Error connecting to Python model');
    }
});

app.listen(3000, () => console.log('Server running on port 3000'));
