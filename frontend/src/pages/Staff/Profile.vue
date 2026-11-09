<template>

    <div class="profile-page">
    
        <div class="page-header">
    
            <h1>My Profile</h1>
    
            <p>
                View and manage your staff profile information.
            </p>
    
        </div>
    
        <div class="profile-card">
    
            <div class="profile-left">
    
                <img
                    src="../../assets/images/profile.jpg"
                    alt="Profile"
                >
    
                <h2>John Doe</h2>
    
                <span>Trek Leader</span>
    
                <button class="edit-btn">
                    Edit Profile
                </button>
    
            </div>
    
            <div class="profile-right">
    
                <div class="info-grid">
    
                    <div class="info-box">
    
                        <label>Email</label>
    
                        <p>john@example.com</p>
    
                    </div>
    
                    <div class="info-box">
    
                        <label>Phone</label>
    
                        <p>+91 9876543210</p>
    
                    </div>
    
                    <div class="info-box">
    
                        <label>Experience</label>
    
                        <p>5 Years</p>
    
                    </div>
    
                    <div class="info-box">
    
                        <label>Treks Completed</label>
    
                        <p>124</p>
    
                    </div>
    
                    <div class="info-box">
    
                        <label>Certification</label>
    
                        <p>Basic Mountaineering Course</p>
    
                    </div>
    
                    <div class="info-box">
    
                        <label>Emergency Contact</label>
    
                        <p>+91 9988776655</p>
    
                    </div>
    
                </div>
    
            </div>
    
        </div>
    
    </div>
    
</template>

<style scoped>
.profile-page{
    padding:35px;
}

.page-header{
    margin-bottom:30px;
}

.page-header h1{
    font-size:2rem;
    margin-bottom:8px;
}

.page-header p{
    color:#6b7280;
}

.profile-card{
    background:#fff;
    border-radius:18px;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
    display:grid;
    grid-template-columns:300px 1fr;
    overflow:hidden;
}

.profile-left{
    background:#2ecc71;
    color:white;
    padding:40px 25px;
    display:flex;
    flex-direction:column;
    align-items:center;
    text-align:center;
}

.profile-left img{
    width:140px;
    height:140px;
    border-radius:50%;
    object-fit:cover;
    border:5px solid white;
    margin-bottom:20px;
}

.profile-left h2{
    margin-bottom:8px;
}

.profile-left span{
    margin-bottom:30px;
    opacity:.9;
}

.edit-btn{
    border:none;
    background:white;
    color:#2ecc71;
    padding:12px 24px;
    border-radius:10px;
    cursor:pointer;
    font-weight:600;
    transition:.3s;
}

.edit-btn:hover{
    transform:translateY(-2px);
}

.profile-right{
    padding:40px;
}

.info-grid{
    display:grid;
    grid-template-columns:repeat(2,1fr);
    gap:25px;
}

.info-box{
    background:#f8f9fa;
    padding:20px;
    border-radius:12px;
}

.info-box label{
    display:block;
    color:#888;
    font-size:14px;
    margin-bottom:8px;
}

.info-box p{
    font-size:16px;
    font-weight:600;
    color:#333;
}

@media(max-width:900px){

    .profile-card{
        grid-template-columns:1fr;
    }

    .info-grid{
        grid-template-columns:1fr;
    }

}
</style>