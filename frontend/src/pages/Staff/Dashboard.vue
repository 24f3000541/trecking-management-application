<template>

    <div class="dashboard">
    
        <div class="welcome-card">
    
            <div>
    
                <h1>Welcome, Trek Leader 👋</h1>
    
                <p>
                    Manage your assigned treks and participants efficiently.
                </p>
    
            </div>
    
            <div class="date-box">
    
                <h3>04 Aug 2026</h3>
    
                <span>Tuesday</span>
    
            </div>
    
        </div>
    
        <div class="stats">
    
            <div class="stat-card">
    
                <i class="bi bi-map-fill"></i>
    
                <h2>5</h2>
    
                <p>Assigned Treks</p>
    
            </div>
    
            <div class="stat-card">
    
                <i class="bi bi-people-fill"></i>
    
                <h2>86</h2>
    
                <p>Total Participants</p>
    
            </div>
    
            <div class="stat-card">
    
                <i class="bi bi-check2-square"></i>
    
                <h2>2</h2>
    
                <p>Pending Attendance</p>
    
            </div>
    
        </div>
    
        <div class="section">
    
            <h2>Today's Assigned Treks</h2>
    
            <div class="trek-list">
    
                <div class="trek-card">
    
                    <img
                        src="../../assets/images/070620-014-The-Tetons.jpg"
                        alt=""
                    >
    
                    <div class="trek-info">
    
                        <h3>Kedarkantha Trek</h3>
    
                        <p>📍 Uttarakhand</p>
    
                        <span>28 Participants</span>
    
                    </div>
    
                </div>
    
                <div class="trek-card">
    
                    <img
                        src="../../assets/images/070620-014-The-Tetons.jpg"
                        alt=""
                    >
    
                    <div class="trek-info">
    
                        <h3>Hampta Pass</h3>
    
                        <p>📍 Himachal Pradesh</p>
    
                        <span>18 Participants</span>
    
                    </div>
    
                </div>
    
            </div>
    
        </div>
    
        <div class="section">
    
            <h2>Upcoming Schedule</h2>
    
            <div class="schedule-card">
    
                <div class="schedule-item">
    
                    <span class="time">10 Aug</span>
    
                    <div>
    
                        <h4>Valley of Flowers</h4>
    
                        <p>Reporting Time : 6:00 AM</p>
    
                    </div>
    
                </div>
    
                <div class="schedule-item">
    
                    <span class="time">15 Aug</span>
    
                    <div>
    
                        <h4>Kedarkantha Trek</h4>
    
                        <p>Reporting Time : 5:30 AM</p>
    
                    </div>
    
                </div>
    
            </div>
    
        </div>
    
    </div>
    
    </template>
    
<style scoped>
.dashboard{
    padding:35px;
}

.welcome-card{
    background:linear-gradient(135deg,#2ecc71,#27ae60);
    color:white;
    padding:30px;
    border-radius:18px;
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:30px;
}

.welcome-card h1{
    margin-bottom:10px;
}

.date-box{
    text-align:right;
}

.date-box h3{
    font-size:1.8rem;
}

.stats{
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:25px;
    margin-bottom:35px;
}

.stat-card{
    background:white;
    border-radius:16px;
    padding:25px;
    text-align:center;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
    transition:.3s;
}

.stat-card:hover{
    transform:translateY(-5px);
}

.stat-card i{
    font-size:2.3rem;
    color:#2ecc71;
    margin-bottom:15px;
}

.stat-card h2{
    font-size:2rem;
    margin-bottom:8px;
}

.stat-card p{
    color:#666;
}

.section{
    margin-top:40px;
}

.section h2{
    margin-bottom:20px;
}

.trek-list{
    display:flex;
    gap:25px;
}

.trek-card{
    width:320px;
    background:white;
    border-radius:16px;
    overflow:hidden;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
    transition:.3s;
}

.trek-card:hover{
    transform:translateY(-6px);
}

.trek-card img{
    width:100%;
    height:180px;
    object-fit:cover;
}

.trek-info{
    padding:18px;
}

.trek-info h3{
    margin-bottom:8px;
}

.trek-info p{
    color:#666;
    margin-bottom:10px;
}

.trek-info span{
    color:#2ecc71;
    font-weight:600;
}

.schedule-card{
    background:white;
    border-radius:16px;
    padding:25px;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
}

.schedule-item{
    display:flex;
    gap:20px;
    align-items:center;
    padding:18px 0;
    border-bottom:1px solid #eee;
}

.schedule-item:last-child{
    border-bottom:none;
}

.time{
    min-width:90px;
    background:#2ecc71;
    color:white;
    padding:10px;
    text-align:center;
    border-radius:10px;
    font-weight:600;
}

@media(max-width:900px){

    .stats{
        grid-template-columns:1fr;
    }

    .trek-list{
        flex-direction:column;
    }

    .trek-card{
        width:100%;
    }

    .welcome-card{
        flex-direction:column;
        align-items:flex-start;
        gap:20px;
    }

    .date-box{
        text-align:left;
    }

}
</style>