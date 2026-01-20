// Dữ liệu từ phân tích
const ronaldoData = {
    goals: 756,
    assists: 216,
    matches: 991,
    goalsPerMatch: 0.763,
    ballonDor: 5,
    championsLeague: 5,
    leagueTitles: 7,
    peakGoals: 61,
    consistency: 1.94
};

const messiData = {
    goals: 563,
    assists: 243,
    matches: 628,
    goalsPerMatch: 0.896,
    ballonDor: 8,
    championsLeague: 4,
    leagueTitles: 12,
    peakGoals: 50,
    consistency: 2.07
};

// Chart 1: So sánh tổng quan
const overviewCtx = document.getElementById('overviewChart').getContext('2d');
const overviewChart = new Chart(overviewCtx, {
    type: 'bar',
    data: {
        labels: ['Tổng bàn thắng', 'Kiến tạo', 'Ballon d\'Or', 'Champions League'],
        datasets: [{
            label: 'Cristiano Ronaldo',
            data: [ronaldoData.goals, ronaldoData.assists, ronaldoData.ballonDor, ronaldoData.championsLeague],
            backgroundColor: '#FF6B6B',
            borderColor: '#FF5252',
            borderWidth: 2
        }, {
            label: 'Lionel Messi',
            data: [messiData.goals, messiData.assists, messiData.ballonDor, messiData.championsLeague],
            backgroundColor: '#4ECDC4',
            borderColor: '#26A69A',
            borderWidth: 2
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: 'top',
            },
            title: {
                display: true,
                text: 'So sánh chỉ số quan trọng'
            }
        },
        scales: {
            y: {
                beginAtZero: true
            }
        }
    }
});

// Chart 2: Ballon d'Or
const ballonDorCtx = document.getElementById('ballonDorChart').getContext('2d');
const ballonDorChart = new Chart(ballonDorCtx, {
    type: 'doughnut',
    data: {
        labels: ['Cristiano Ronaldo', 'Lionel Messi'],
        datasets: [{
            data: [ronaldoData.ballonDor, messiData.ballonDor],
            backgroundColor: ['#FF6B6B', '#4ECDC4'],
            borderColor: ['#FF5252', '#26A69A'],
            borderWidth: 2
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: 'bottom',
            },
            title: {
                display: true,
                text: 'Ballon d\'Or Comparison'
            }
        }
    }
});

// Chart 3: Hiệu suất theo độ tuổi (dữ liệu mẫu)
const agePerformanceCtx = document.getElementById('agePerformanceChart').getContext('2d');
const agePerformanceChart = new Chart(agePerformanceCtx, {
    type: 'line',
    data: {
        labels: ['17', '20', '23', '26', '29', '32', '35', '38'],
        datasets: [{
            label: 'Ronaldo (Goals per Season)',
            data: [5, 12, 42, 55, 61, 44, 24, 44],
            borderColor: '#FF6B6B',
            backgroundColor: 'rgba(255, 107, 107, 0.1)',
            tension: 0.4,
            fill: true
        }, {
            label: 'Messi (Goals per Season)',
            data: [1, 16, 34, 50, 41, 34, 30, 25],
            borderColor: '#4ECDC4',
            backgroundColor: 'rgba(78, 205, 196, 0.1)',
            tension: 0.4,
            fill: true
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: 'top',
            },
            title: {
                display: true,
                text: 'Hiệu suất theo độ tuổi'
            }
        },
        scales: {
            y: {
                beginAtZero: true,
                title: {
                    display: true,
                    text: 'Bàn thắng'
                }
            },
            x: {
                title: {
                    display: true,
                    text: 'Độ tuổi'
                }
            }
        }
    }
});

// Tính toán GOAT Score
function calculateGoatScore() {
    const ronaldoScore = 
        (ronaldoData.goals * 0.3) +
        (ronaldoData.goalsPerMatch * 1000 * 0.25) +
        (ronaldoData.assists * 0.15) +
        (ronaldoData.consistency * 10 * 0.1) +
        (ronaldoData.ballonDor * 20);
    
    const messiScore = 
        (messiData.goals * 0.3) +
        (messiData.goalsPerMatch * 1000 * 0.25) +
        (messiData.assists * 0.15) +
        (messiData.consistency * 10 * 0.1) +
        (messiData.ballonDor * 20);
    
    return { ronaldo: ronaldoScore, messi: messiScore };
}

// Hiển thị kết quả
const scores = calculateGoatScore();
const winnerElement = document.getElementById('winner');
const scoreElement = document.querySelector('.score .value');

if (scores.messi > scores.ronaldo) {
    winnerElement.textContent = 'Lionel Messi';
    scoreElement.textContent = `Messi ${((scores.messi / (scores.messi + scores.ronaldo)) * 100).toFixed(1)}% vs Ronaldo ${((scores.ronaldo / (scores.messi + scores.ronaldo)) * 100).toFixed(1)}%`;
} else {
    winnerElement.textContent = 'Cristiano Ronaldo';
    scoreElement.textContent = `Ronaldo ${((scores.ronaldo / (scores.messi + scores.ronaldo)) * 100).toFixed(1)}% vs Messi ${((scores.messi / (scores.messi + scores.ronaldo)) * 100).toFixed(1)}%`;
}

// Animation cho cards
document.addEventListener('DOMContentLoaded', function() {
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        
        setTimeout(() => {
            card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 200);
    });
    
    // Animation cho winner card
    const winnerCard = document.querySelector('.winner-card');
    winnerCard.style.opacity = '0';
    winnerCard.style.transform = 'scale(0.8)';
    
    setTimeout(() => {
        winnerCard.style.transition = 'opacity 0.8s ease, transform 0.8s ease';
        winnerCard.style.opacity = '1';
        winnerCard.style.transform = 'scale(1)';
    }, 1000);
});
