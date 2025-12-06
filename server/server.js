const mqtt = require('mqtt');
const logger = require('./logger');

const BROKER = 'mqtt://localhost:1883';
const TOPICS = ['plant/temp', 'plant/pressure', 'plant/vibration'];

const client = mqtt.connect(BROKER);

client.on('connect', () => {
    console.log('Connected to MQTT broker');
    TOPICS.forEach(topic => {
        client.subscribe(topic);
        console.log(`Subscribed to ${topic}`);
    });
});

client.on('message', (topic, message) => {
    const data = JSON.parse(message.toString());
    const sensorType = topic.split('/')[1];
    
    logger.logData(sensorType, data.value);
    console.log(`[${sensorType}] ${data.value}`);
});

client.on('error', (err) => {
    console.error('Connection error:', err);
});

process.on('SIGINT', () => {
    console.log('\nShutting down server...');
    client.end();
    process.exit();
});
