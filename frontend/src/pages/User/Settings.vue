<template>

    <div class="settings-page">
    
        <h1>Settings</h1>
    
        <div class="settings-card">
    
            <h2>Notifications</h2>
    
            <div class="setting-item">
                <div>
                    <h3>Email Notifications</h3>
                    <p>Receive booking confirmations and trek updates.</p>
                </div>
                <input type="checkbox" checked>
            </div>
    
            <div class="setting-item">
                <div>
                    <h3>SMS Notifications</h3>
                    <p>Receive important alerts through SMS.</p>
                </div>
                <input type="checkbox">
            </div>
    
        </div>
    
        <div class="settings-card">
    
            <h2>Privacy</h2>
    
            <div class="setting-item">
                <div>
                    <h3>Profile Visibility</h3>
                    <p>Control who can see your profile.</p>
                </div>
    
                <select>
                    <option>Public</option>
                    <option>Friends Only</option>
                    <option>Private</option>
                </select>
    
            </div>
    
        </div>
    
        <div class="settings-card">
    
            <h2>Security</h2>
    
            <button class="action-btn">
                Change Password
            </button>
    
        </div>
    
        <div class="settings-card danger">
    
            <h2>Account</h2>
    
            <button class="delete-btn">
                Delete Account
            </button>
    
        </div>
    
    </div>
    
    </template>

<style scoped>

.settings-page{
    min-height:100vh;
    background:#f4f6f9;
    padding:35px;
}

.settings-page h1{
    font-size:2rem;
    margin-bottom:30px;
}

.settings-card{
    background:#fff;
    border-radius:16px;
    padding:25px;
    margin-bottom:25px;
    box-shadow:0 8px 20px rgba(0,0,0,.06);
}

.settings-card h2{
    margin-bottom:20px;
    color:#1f2937;
}

.setting-item{
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:18px 0;
    border-bottom:1px solid #eee;
}

.setting-item:last-child{
    border-bottom:none;
}

.setting-item h3{
    margin-bottom:6px;
    font-size:16px;
}

.setting-item p{
    color:#6b7280;
    font-size:14px;
}

.setting-item input[type="checkbox"]{
    width:22px;
    height:22px;
    cursor:pointer;
}

.setting-item input[type="text"]{
    width:260px;
    padding:10px 14px;
    border:1px solid #ddd;
    border-radius:8px;
    outline:none;
}

.setting-item select{
    padding:10px 15px;
    border:1px solid #ddd;
    border-radius:8px;
    outline:none;
}

.action-btn{
    padding:12px 22px;
    border:none;
    background:#2ecc71;
    color:#fff;
    border-radius:10px;
    cursor:pointer;
    transition:.3s;
}

.action-btn:hover{
    background:#27ae60;
}

.delete-btn{
    padding:12px 22px;
    border:none;
    background:#ef4444;
    color:#fff;
    border-radius:10px;
    cursor:pointer;
    transition:.3s;
}

.delete-btn:hover{
    background:#dc2626;
}

.danger{
    border-left:5px solid #ef4444;
}

@media(max-width:768px){

    .setting-item{
        flex-direction:column;
        align-items:flex-start;
        gap:15px;
    }

    .setting-item input[type="text"]{
        width:100%;
    }

}

</style>