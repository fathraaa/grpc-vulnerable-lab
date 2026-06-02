const { LoginRequest, LoginReply } = require('./auth_pb.js');
const { AuthServiceClient } = require('./auth_grpc_web_pb.js');

// Point to Envoy which now serves both the frontend and gRPC traffic on the same origin
const envoyUrl = window.location.origin;
const client = new AuthServiceClient(envoyUrl);

document.getElementById('loginForm').addEventListener('submit', (e) => {
    e.preventDefault();
    
    const usernameInput = document.getElementById('username');
    const passwordInput = document.getElementById('password');
    const btnText = document.querySelector('#loginBtn span');
    const spinner = document.getElementById('spinner');
    const messageBox = document.getElementById('messageBox');
    const btn = document.getElementById('loginBtn');
    
    // UI Loading state
    btnText.style.display = 'none';
    spinner.style.display = 'block';
    btn.style.pointerEvents = 'none';
    messageBox.className = 'message-box hidden';
    
    const request = new LoginRequest();
    request.setUsername(usernameInput.value);
    request.setPassword(passwordInput.value);
    
    client.login(request, {}, (err, response) => {
        // Restore UI
        btnText.style.display = 'block';
        spinner.style.display = 'none';
        btn.style.pointerEvents = 'auto';

        if (err) {
            messageBox.textContent = `gRPC Error: ${err.message}`;
            messageBox.className = 'message-box show error';
        } else {
            messageBox.textContent = response.getMessage();
            messageBox.className = `message-box show ${response.getSuccess() ? 'success' : 'error'}`;
        }
    });
});
