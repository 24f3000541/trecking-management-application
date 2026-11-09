<template>
    <header class="topbar">
        <div class="left-section">
            <h2>Welcome Back!</h2>
            <p>Let's plan your next adventure.</p>
        </div>
        <div class="right-section">
            <div class="search-box">
                <i class="bi bi-search"></i>
                <input type="text" placeholder="Search...">
            </div>
            <button class="notification-btn">
                <i class="bi bi-bell"></i>
                <span class="notification-dot"></span>
            </button>
    
            <div class="profile">
                <div class="profile-avatar">
                    <i class="bi bi-person-circle"></i>
                </div>
                <div>
                    <h4>Chetan</h4>
                    <p>Trekker</p>
                </div>
            </div>
        </div>
    </header>
</template>


<style scoped>

.topbar{
    height:80px;
    background:#fff;
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:0 35px;
    border-bottom:1px solid #e5e7eb;
}

.left-section h2{
    margin:0;
    font-size:1.6rem;
    font-weight:700;
    color:#1f2937;
}

.left-section p{
    margin-top:4px;
    color:#6b7280;
    font-size:14px;
}

.right-section{
    display:flex;
    align-items:center;
    gap:20px;
}

.search-box{
    width:300px;
    height:45px;
    background:#f3f4f6;
    border-radius:12px;
    display:flex;
    align-items:center;
    padding:0 15px;
}

.search-box i{
    color:#6b7280;
    margin-right:10px;
}

.search-box input{
    flex:1;
    border:none;
    outline:none;
    background:transparent;
    font-size:15px;
}

.notification-btn{
    width:45px;
    height:45px;
    border:none;
    border-radius:12px;
    background:#f3f4f6;
    cursor:pointer;
    position:relative;
    transition:.3s;
}

.notification-btn i{
    font-size:18px;
    color:#374151;
}

.notification-btn:hover{
    background:#e5e7eb;
}

.notification-dot{
    width:9px;
    height:9px;
    background:#ef4444;
    border-radius:50%;
    position:absolute;
    top:10px;
    right:10px;
}

.profile{
    display:flex;
    align-items:center;
    gap:12px;
    cursor:pointer;
}

.profile img{
    width:48px;
    height:48px;
    border-radius:50%;
    object-fit:cover;
}

.profile h4{
    margin:0;
    font-size:15px;
    color:#111827;
}

.profile p{
    margin:2px 0 0;
    font-size:13px;
    color:#6b7280;
}
.profile-avatar{
    font-size:42px;
    color:#6b7280;
}

</style>
