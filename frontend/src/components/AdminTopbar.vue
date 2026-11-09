<template>

    <div class="topbar">
    
        <div>
    
            <h1>Admin Dashboard</h1>
            <p>Welcome back, Administrator</p>
    
        </div>
    
        <div class="topbar-right">
    
            <div class="search-box">
    
                <i class="bi bi-search"></i>
    
                <input
                    type="text"
                    placeholder="Search..."
                >
    
            </div>
    
            <button class="icon-btn">
                <i class="bi bi-bell-fill"></i>
            </button>
    
            <div class="profile">
    
                <img
                    src="https://i.pravatar.cc/100"
                    alt="Admin"
                >
    
                <div>
    
                    <h4>Admin</h4>
                    <p>Administrator</p>
    
                </div>
    
            </div>
    
        </div>
    
    </div>
    
    </template>
    
    <style scoped>
    
    .topbar{
        height:80px;
        background:#fff;
        display:flex;
        justify-content:space-between;
        align-items:center;
        padding:0 35px;
        box-shadow:0 4px 15px rgba(0,0,0,.06);
    }
    
    .topbar h1{
        font-size:1.8rem;
        color:#1f2937;
        margin-bottom:5px;
    }
    
    .topbar p{
        color:#6b7280;
    }
    
    .topbar-right{
        display:flex;
        align-items:center;
        gap:20px;
    }
    
    .search-box{
        display:flex;
        align-items:center;
        background:#f3f4f6;
        padding:10px 15px;
        border-radius:10px;
        gap:10px;
    }
    
    .search-box input{
        border:none;
        background:transparent;
        outline:none;
        width:220px;
    }
    
    .icon-btn{
        width:45px;
        height:45px;
        border:none;
        border-radius:50%;
        background:#f3f4f6;
        cursor:pointer;
        transition:.3s;
    }
    
    .icon-btn:hover{
        background:#2ecc71;
        color:#fff;
    }
    
    .profile{
        display:flex;
        align-items:center;
        gap:12px;
    }
    
    .profile img{
        width:48px;
        height:48px;
        border-radius:50%;
        object-fit:cover;
    }
    
    .profile h4{
        margin:0;
        color:#1f2937;
    }
    
    .profile p{
        margin:0;
        font-size:13px;
    }
    
    </style>