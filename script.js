// Wait for the HTML document to fully load before running the script
document.addEventListener('DOMContentLoaded', () => {
    
    // Select the button element
    const helloBtn = document.getElementById('hello-btn');
    
    // Add a click event listener
    helloBtn.addEventListener('click', () => {
        alert("Hi there! Thanks for visiting my student portfolio.");
    });
    
});