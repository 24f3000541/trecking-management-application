<template>

    <header class="topbar">
    
        <div class="left">
    
            <h2>Staff Portal</h2>
    
            <p>
                Manage your assigned treks and participants.
            </p>
    
        </div>
    
        <div class="right">
    
            <button class="notification">
    
                <i class="bi bi-bell"></i>
    
                <span class="badge">3</span>
    
            </button>
    
            <div class="profile">
    
                <img src="https://i.pravatar.cc/150?img=12" alt="Staff">
                <div>
                    <h4>John Doe</h4>
                    <p>Trek Leader</p>
                </div>
            </div>
        </div>
    </header>
 </template>
    
<script setup>
    
</script>
    
<style scoped>
    
    .topbar{
        height:80px;
        background:white;
        display:flex;
        justify-content:space-between;
        align-items:center;
        padding:0 35px;
        box-shadow:0 4px 12px rgba(0,0,0,.06);
    }
    
    .left h2{
        font-size:1.8rem;
        margin-bottom:5px;
    }
    
    .left p{
        color:#6b7280;
        font-size:.95rem;
    }
    
    .right{
        display:flex;
        align-items:center;
        gap:25px;
    }
    
    .notification{
        width:48px;
        height:48px;
        border:none;
        border-radius:50%;
        background:#f3f4f6;
        cursor:pointer;
        position:relative;
        transition:.3s;
    }
    
    .notification:hover{
        background:#e5e7eb;
    }
    
    .notification i{
        font-size:1.3rem;
    }
    
    .badge{
        position:absolute;
        top:-4px;
        right:-2px;
        width:20px;
        height:20px;
        border-radius:50%;
        background:#ef4444;
        color:white;
        font-size:12px;
        display:flex;
        justify-content:center;
        align-items:center;
    }
    
    .profile{
        display:flex;
        align-items:center;
        gap:12px;
    }
    
    .profile img{
        width:50px;
        height:50px;
        border-radius:50%;
        object-fit:cover;
    }
    
    .profile h4{
        margin:0;
        font-size:1rem;
    }
    
    .profile p{
        margin:2px 0 0;
        color:#6b7280;
        font-size:.85rem;
    }
    
</style>