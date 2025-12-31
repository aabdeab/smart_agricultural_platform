const jwt = require('jsonwebtoken');

module.exports = (io) => {
  io.on('connection', (socket) => {
    console.log('New client connected:', socket.id);

    // Authenticate socket connection
    const token = socket.handshake.auth.token;
    
    if (token) {
      try {
        const decoded = jwt.verify(token, process.env.JWT_SECRET);
        socket.userId = decoded.id;
        
        // Join user-specific room
        socket.join(decoded.id.toString());
        console.log(`User ${decoded.id} joined their room`);
      } catch (error) {
        console.error('Socket authentication error:', error);
      }
    }

    // Handle sensor data subscription
    socket.on('subscribe-sensor', (sensorId) => {
      socket.join(`sensor-${sensorId}`);
      console.log(`Socket ${socket.id} subscribed to sensor ${sensorId}`);
    });

    socket.on('unsubscribe-sensor', (sensorId) => {
      socket.leave(`sensor-${sensorId}`);
      console.log(`Socket ${socket.id} unsubscribed from sensor ${sensorId}`);
    });

    // Handle irrigation zone subscription
    socket.on('subscribe-irrigation', (zoneId) => {
      socket.join(`irrigation-${zoneId}`);
      console.log(`Socket ${socket.id} subscribed to irrigation zone ${zoneId}`);
    });

    socket.on('unsubscribe-irrigation', (zoneId) => {
      socket.leave(`irrigation-${zoneId}`);
      console.log(`Socket ${socket.id} unsubscribed from irrigation zone ${zoneId}`);
    });

    // Handle disconnection
    socket.on('disconnect', () => {
      console.log('Client disconnected:', socket.id);
    });

    // Ping-pong for connection health
    socket.on('ping', () => {
      socket.emit('pong');
    });
  });

  // Helper function to emit to specific user
  io.emitToUser = (userId, event, data) => {
    io.to(userId.toString()).emit(event, data);
  };

  // Helper function to emit to sensor subscribers
  io.emitToSensor = (sensorId, event, data) => {
    io.to(`sensor-${sensorId}`).emit(event, data);
  };

  // Helper function to emit to irrigation zone subscribers
  io.emitToIrrigation = (zoneId, event, data) => {
    io.to(`irrigation-${zoneId}`).emit(event, data);
  };
};
