const aedes = require('aedes')();
const server = require('net').createServer(aedes.handle);
const port = 1883;

server.listen(port, () => {
    console.log(`MQTT broker running on port ${port}`);
});

aedes.on('client', (client) => {
    console.log(`Client connected: ${client.id}`);
});

aedes.on('publish', (packet, client) => {
    if (client) {
        console.log(`Message from ${client.id}: ${packet.topic}`);
    }
});
