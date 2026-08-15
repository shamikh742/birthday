// Function to switch between pages
function nextPage(pageNumber) {
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });
    document.getElementById('page' + pageNumber).classList.add('active');
}

// Function to blow out candle
function blowCandle() {
    const flame = document.getElementById('flame');
    const nextBtn = document.getElementById('nextBtn');
    
    // Extinguish candle
    flame.classList.add('off');
    
    // Enable Next Button
    nextBtn.classList.remove('disabled');
}

// Function to restart presentation
function restart() {
    const flame = document.getElementById('flame');
    const nextBtn = document.getElementById('nextBtn');
    
    flame.classList.remove('off');
    nextBtn.classList.add('disabled');
    
    nextPage(1);
}