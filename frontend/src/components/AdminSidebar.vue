<template>

    <div class="sidebar">
    
        <div class="logo">
            Trek<span>Mate</span>
            <p>Admin Panel</p>
        </div>
    
        <nav>
    
            <RouterLink
                to="/admin/dashboard"
                class="menu-item"
            >
                <i class="bi bi-grid-fill"></i>
                Dashboard
            </RouterLink>
    
            <RouterLink
                to="/admin/treks"
                class="menu-item"
            >
                <i class="bi bi-signpost-2-fill"></i>
                Treks
            </RouterLink>
    
            <RouterLink
                to="/admin/users"
                class="menu-item"
            >
                <i class="bi bi-people-fill"></i>
                Users
            </RouterLink>
    
            <RouterLink
                to="/admin/bookings"
                class="menu-item"
            >
                <i class="bi bi-calendar-check-fill"></i>
                Bookings
            </RouterLink>
    
            <!-- <RouterLink
                to="/admin/reports"
                class="menu-item"
            >
                <i class="bi bi-bar-chart-fill"></i>
                Reports
            </RouterLink> -->
    
            <RouterLink
                to="/admin/settings"
                class="menu-item"
            >
                <i class="bi bi-gear-fill"></i>
                Settings
            </RouterLink>
    
        </nav>
    
        <div class="logout">
    
            <RouterLink
                to="/"
                class="logout-btn"
            >
                <i class="bi bi-box-arrow-right"></i>
                Logout
            </RouterLink>
    
        </div>
    
    </div>
    
    </template>
    
    <script setup>
    
    import { RouterLink } from 'vue-router';
    
    </script>
    
    <style scoped>
    
    .sidebar{
        width:260px;
        height:100vh;
        background:#1f2937;
        position:fixed;
        left:0;
        top:0;
        display:flex;
        flex-direction:column;
        justify-content:space-between;
        padding:25px 20px;
    }
    
    .logo{
        color:#fff;
        font-size:2rem;
        font-weight:700;
    }
    
    .logo span{
        color:#2ecc71;
    }
    
    .logo p{
        font-size:.9rem;
        color:#9ca3af;
        margin-top:5px;
    }
    
    nav{
        display:flex;
        flex-direction:column;
        gap:10px;
        margin-top:40px;
    }
    
    .menu-item{
        text-decoration:none;
        color:#d1d5db;
        padding:14px 18px;
        border-radius:10px;
        display:flex;
        align-items:center;
        gap:15px;
        transition:.3s;
        font-size:15px;
    }
    
    .menu-item:hover{
        background:#374151;
        color:#fff;
    }
    
    .menu-item.router-link-active{
        background:#2ecc71;
        color:#fff;
    }
    
    .menu-item i{
        font-size:18px;
    }
    
    .logout{
        margin-bottom:20px;
    }
    
    .logout-btn{
        display:flex;
        align-items:center;
        gap:15px;
        text-decoration:none;
        color:#ef4444;
        padding:14px 18px;
        border-radius:10px;
        transition:.3s;
    }
    
    .logout-btn:hover{
        background:#374151;
    }
    
    </style>