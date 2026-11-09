<template>

    <aside class="sidebar">
    
        <div class="logo">
    
            <i class="bi bi-tree-fill"></i>
    
            <span>TrekMate</span>
    
        </div>
    
        <nav class="sidebar-menu">
    
            <RouterLink to="/user/dashboard" class="menu-item" active-class="active">
    
                <i class="bi bi-house-door"></i>
    
                <span>Dashboard</span>
    
            </RouterLink>
    
            <RouterLink to="/user/browse" class="menu-item" active-class="active">
    
                <i class="bi bi-map"></i>
    
                <span>Browse Treks</span>
    
            </RouterLink>
    
            <RouterLink to="/user/bookings" class="menu-item" active-class="active">
    
                <i class="bi bi-calendar-check"></i>
    
                <span>My Bookings</span>
    
            </RouterLink>
    
            <RouterLink to="/user/history" class="menu-item" active-class="active">
    
                <i class="bi bi-clock-history"></i>
    
                <span>Trek History</span>
    
            </RouterLink>
    
            <RouterLink to="/user/profile" class="menu-item" active-class="active">
    
                <i class="bi bi-person-circle"></i>
    
                <span>Profile</span>
    
            </RouterLink>
    
        </nav>

        <button
            type="button"
            class="menu-item logout-item"
            @click="logout"
        >
            <i class="bi bi-box-arrow-right"></i>
            <span>Logout</span>
        </button>
    
    </aside>
    
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const logout = () => {
    localStorage.removeItem('token')
    router.replace('/')
}
</script>

<style scoped>
.sidebar{
    width:260px;
    height:100vh;
    background:#1f2937;
    color:#fff;
    display:flex;
    flex-direction:column;
    justify-content:space-between;
    position:fixed;
    left:0;
    top:0;
    padding:30px 20px;
}

.logo{
    display:flex;
    align-items:center;
    gap:12px;
    font-size:1.6rem;
    font-weight:700;
    color:#2ecc71;
    margin-bottom:40px;
}

.logo i{
    font-size:1.8rem;
}

.sidebar-menu{
    display:flex;
    flex-direction:column;
    gap:12px;
}

.menu-item{
    display:flex;
    align-items:center;
    gap:15px;
    padding:14px 18px;
    text-decoration:none;
    color:#d1d5db;
    border-radius:12px;
    transition:.3s;
    font-size:15px;
}

.menu-item i{
    font-size:18px;
}

.menu-item:hover{
    background:rgba(255,255,255,.08);
    color:#fff;
}

.active{
    background:#2ecc71;
    color:#fff;
}

.logout{
    border-top:1px solid rgba(255,255,255,.1);
    padding-top:20px;
}

.logout-item {
    width: 100%;
    box-sizing: border-box;
    display: flex;
    align-items: center;
    gap: 15px;

    padding: 14px 18px;

    background: transparent;
    border: none;
    border-radius: 12px;

    color: #d1d5db;
    text-align: left;
    font-family: inherit;
    font-size: 15px;

    cursor: pointer;
    transition: .3s;
}

.logout-item i {
    font-size: 18px;
    flex-shrink: 0;
}

.logout-item:hover {
    background: rgba(255, 138, 138, .12);
    color: #ffb3b3;
}

</style>