const fs = require('fs');
const path = require('path');

const LOG_FILE = path.join(__dirname, '../data/sensor_log.csv');

function ensureLogFile() {
    const dir = path.dirname(LOG_FILE);
    if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
    }
    
    if (!fs.existsSync(LOG_FILE)) {
        fs.writeFileSync(LOG_FILE, 'timestamp,sensor,value\n');
    }
}

function logData(sensor, value) {
    ensureLogFile();
    
    const timestamp = new Date().toISOString();
    const row = `${timestamp},${sensor},${value}\n`;
    
    fs.appendFileSync(LOG_FILE, row);
}

module.exports = { logData };
