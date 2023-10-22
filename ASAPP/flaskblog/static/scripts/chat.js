document.addEventListener('DOMContentLoaded', () => {
    var socket = io();

    socket.on('connect', () => {
        socket.send("i am connected");
    });

    socket.on('message', data => {
        console.log('Message received: ${data}')
    });
})