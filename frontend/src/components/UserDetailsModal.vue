<template>

    <div class="overlay">
    
        <div class="user-modal">
    
            <button
                class="close-btn"
                @click="emit('close')"
            >
                <i class="bi bi-x-lg"></i>
            </button>
    
            <div class="header">
    
                <div class="profile-image">
                    <i class="bi bi-person-circle"></i>
                </div>
    
                <div>
                    <h2>Chetan Varma</h2>
                    <p>Registered User</p>
                </div>
    
            </div>
    
            <div class="details">
    
                <div class="detail-item">
                    <label>Email</label>
                    <span>chetan@gmail.com</span>
                </div>
    
                <div class="detail-item">
                    <label>Phone</label>
                    <span>9876543210</span>
                </div>
    
                <div class="detail-item">
                    <label>Age</label>
                    <span>21</span>
                </div>
    
                <div class="detail-item">
                    <label>Gender</label>
                    <span>Male</span>
                </div>
    
                <div class="detail-item">
                    <label>Emergency Contact</label>
                    <span>9123456780</span>
                </div>
    
                <div class="detail-item">
                    <label>Total Bookings</label>
                    <span>6</span>
                </div>
    
                <div class="detail-item">
                    <label>Completed Treks</label>
                    <span>4</span>
                </div>
    
                <div class="detail-item">
                    <label>Joined On</label>
                    <span>12 Jan 2026</span>
                </div>
    
            </div>
    
            <div class="actions">
    
                <button class="close-modal" @click="emit('close')">Close</button>
    
            </div>
    
        </div>
    
    </div>
    
    </template>
    
    <script setup>
    
    const emit=defineEmits([
        "close"
    ])
    
    </script>
    
    <style scoped>
    
    .overlay{
        position:fixed;
        inset:0;
        background:rgba(0,0,0,.55);
        backdrop-filter:blur(5px);
        display:flex;
        justify-content:center;
        align-items:center;
        z-index:1000;
    }
    
    .user-modal{
        width:650px;
        max-width:90%;
        background:#fff;
        border-radius:18px;
        padding:35px;
        position:relative;
    }
    
    .close-btn{
        position:absolute;
        top:20px;
        right:20px;
        width:40px;
        height:40px;
        border:none;
        border-radius:50%;
        background:#eee;
        cursor:pointer;
        transition:.3s;
    }
    
    .close-btn:hover{
        background:#ddd;
    }
    
    .header{
        display:flex;
        align-items:center;
        gap:20px;
        margin-bottom:35px;
    }
    
    .profile-image{
        font-size:80px;
        color:#2ecc71;
    }
    
    .header h2{
        margin-bottom:5px;
    }
    
    .header p{
        color:#6b7280;
    }
    
    .details{
        display:grid;
        grid-template-columns:1fr 1fr;
        gap:20px;
    }
    
    .detail-item{
        background:#f8f9fa;
        padding:15px;
        border-radius:10px;
    }
    
    .detail-item label{
        display:block;
        color:#6b7280;
        font-size:14px;
        margin-bottom:8px;
    }
    
    .detail-item span{
        font-weight:600;
        color:#1f2937;
    }
    
    .actions{
        display:flex;
        justify-content:flex-end;
        margin-top:35px;
    }
    
    .close-modal{
        border:none;
        background:#2ecc71;
        color:#fff;
        padding:12px 24px;
        border-radius:10px;
        cursor:pointer;
        transition:.3s;
    }
    
    .close-modal:hover{
        background:#27ae60;
    }
    
    @media(max-width:768px){
    
        .details{
            grid-template-columns:1fr;
        }
    
        .header{
            flex-direction:column;
            text-align:center;
        }
    
    }
    
    </style>