<template>

    <div class="settings-page">
    
        <div class="page-header">
    
            <h1>Settings</h1>
    
            <p>
                Manage your TrekMate platform settings.
            </p>
    
        </div>
    
        <div class="settings-card">
    
            <div class="input-group">
    
                <label>Website Name</label>
    
                <input
                    type="text"
                    placeholder="TrekMate"
                >
    
            </div>
    
            <div class="input-group">
    
                <label>Contact Email</label>
    
                <input
                    type="email"
                    placeholder="support@trekmate.com"
                >
    
            </div>
    
            <div class="input-group">
    
                <label>Support Phone</label>
    
                <input
                    type="text"
                    placeholder="+91 9876543210"
                >
    
            </div>
    
            <div class="input-group">
    
                <label>Default Booking Limit</label>
    
                <input
                    type="number"
                    placeholder="20"
                >
    
            </div>
    
            <div class="input-group">
    
                <label>Booking Approval</label>
    
                <select>
    
                    <option>Manual Approval</option>
    
                    <option>Automatic Approval</option>
    
                </select>
    
            </div>
    
            <div class="checkbox-group">
    
                <label>
    
                    <input type="checkbox">
    
                    Enable Email Notifications
    
                </label>
    
            </div>
    
            <button class="save-btn">
    
                Save Settings
    
            </button>
    
        </div>
    
    </div>
    
    </template>

<style scoped>
.settings-page{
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

.settings-card{
    width:700px;
    max-width:100%;
    background:#fff;
    padding:35px;
    border-radius:18px;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
}

.input-group{
    display:flex;
    flex-direction:column;
    margin-bottom:22px;
}

.input-group label{
    margin-bottom:8px;
    font-weight:600;
}

.input-group input,
.input-group select{
    padding:13px 16px;
    border:1px solid #ddd;
    border-radius:10px;
    outline:none;
    font-size:15px;
    transition:.3s;
}

.input-group input:focus,
.input-group select:focus{
    border-color:#2ecc71;
    box-shadow:0 0 8px rgba(46,204,113,.2);
}

.checkbox-group{
    margin:25px 0;
}

.checkbox-group label{
    display:flex;
    align-items:center;
    gap:10px;
    cursor:pointer;
    font-weight:500;
}

.checkbox-group input{
    width:18px;
    height:18px;
}

.save-btn{
    width:100%;
    padding:15px;
    border:none;
    border-radius:10px;
    background:#2ecc71;
    color:#fff;
    font-size:16px;
    cursor:pointer;
    transition:.3s;
}

.save-btn:hover{
    background:#27ae60;
}
</style>