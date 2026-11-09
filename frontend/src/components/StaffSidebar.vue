<template>

    <aside class="sidebar">
    
        <div class="logo">
    
            Trek<span>Mate</span>
    
        </div>
    
        <nav>
    
            <RouterLink
                to="/staff/dashboard"
                active-class="active-link"
            >
                <i class="bi bi-speedometer2"></i>
                Dashboard
            </RouterLink>
    
            <RouterLink
                to="/staff/assignedtreks"
                active-class="active-link"
            >
                <i class="bi bi-map"></i>
                Assigned Treks
            </RouterLink>
    
            <RouterLink
                to="/staff/participants"
                active-class="active-link"
            >
                <i class="bi bi-people"></i>
                Participants
            </RouterLink>
    
            <RouterLink
                to="/staff/attendence"
                active-class="active-link"
            >
                <i class="bi bi-check2-square"></i>
                Attendance
            </RouterLink>
    
            <RouterLink
                to="/staff/profile"
                active-class="active-link"
            >
                <i class="bi bi-person-circle"></i>
                Profile
            </RouterLink>
    
            <RouterLink
                to="/staff/settings"
                active-class="active-link"
            >
                <i class="bi bi-gear"></i>
                Settings
            </RouterLink>
    
        </nav>
    
        <div class="logout">
    
            <button>
    
                <i class="bi bi-box-arrow-right"></i>
    
                Logout
    
            </button>
    
        </div>
    
    </aside>
    
    </template>
    
    <script setup>
    import { RouterLink } from "vue-router";
    </script>
    
    <style scoped>
    
    .sidebar{
        width:260px;
        height:100vh;
        position:fixed;
        top:0;
        left:0;
        background:#1f2937;
        color:white;
        display:flex;
        flex-direction:column;
    }
    
    .logo{
        font-size:2rem;
        font-weight:700;
        text-align:center;
        padding:30px 0;
    }
    
    .logo span{
        color:#2ecc71;
    }
    
    nav{
        display:flex;
        flex-direction:column;
        padding:10px 15px;
        flex:1;
    }
    
    nav a{
        color:#d1d5db;
        text-decoration:none;
        padding:14px 18px;
        border-radius:10px;
        margin-bottom:10px;
        display:flex;
        align-items:center;
        gap:14px;
        transition:.3s;
        font-size:15px;
    }
    
    nav a:hover{
        background:#374151;
        color:white;
    }
    
    .active-link{
        background:#2ecc71;
        color:white;
    }
    
    .logout{
        padding:20px;
    }
    
    .logout button{
        width:100%;
        border:none;
        background:#ef4444;
        color:white;
        padding:14px;
        border-radius:10px;
        cursor:pointer;
        display:flex;
        justify-content:center;
        align-items:center;
        gap:10px;
        font-size:15px;
        transition:.3s;
    }
    
    .logout button:hover{
        background:#dc2626;
    }
    
</style>