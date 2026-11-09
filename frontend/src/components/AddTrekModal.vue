<template>

    <div class="overlay">
    
        <div class="trek-modal">
    
            <button
                class="close-btn"
                @click="emit('close')"
            >
                <i class="bi bi-x-lg"></i>
            </button>
    
            <h2>Add Trek</h2>
    
            <form @submit.prevent>
    
                <div class="input-group">
                    <label>Trek Name</label>
                    <input type="text">
                </div>
    
                <div class="input-group">
                    <label>Location</label>
                    <input type="text">
                </div>
    
                <div class="input-group">
                    <label>Difficulty</label>
    
                    <select>
                        <option>Easy</option>
                        <option>Moderate</option>
                        <option>Hard</option>
                    </select>
    
                </div>
    
                <div class="input-group">
                    <label>Duration</label>
                    <input type="text">
                </div>
    
                <div class="input-group">
                    <label>Price</label>
                    <input type="number">
                </div>
    
                <div class="input-group">
                    <label>Available Slots</label>
                    <input type="number">
                </div>
    
                <div class="input-group">
                    <label>Description</label>
                    <textarea rows="4"></textarea>
                </div>
    
                <div class="input-group">
                    <label>Upload Image</label>
                    <input type="file">
                </div>
    
                <button
                    type="button"
                    class="save-btn"
                >
                    Save Trek
                </button>
    
            </form>
    
        </div>
    
    </div>
    
    </template>
    
    <script setup>
    
    const emit = defineEmits(["close"]);
    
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
        z-index:9999;
    }
    
    .trek-modal{
        width:650px;
        max-width:90%;
        background:white;
        border-radius:18px;
        padding:35px;
        position:relative;
        max-height:90vh;
        overflow-y:auto;
        box-shadow:0 20px 50px rgba(0,0,0,.3);
    }
    
    .close-btn{
        position:absolute;
        top:20px;
        right:20px;
        width:40px;
        height:40px;
        border:none;
        border-radius:50%;
        cursor:pointer;
        background:#eee;
    }
    
    .close-btn:hover{
        background:#ddd;
    }
    
    .input-group{
        display:flex;
        flex-direction:column;
        margin-bottom:18px;
    }
    
    .input-group label{
        margin-bottom:8px;
        font-weight:600;
    }
    
    .input-group input,
    .input-group select,
    .input-group textarea{
        padding:12px;
        border:1px solid #ddd;
        border-radius:10px;
        outline:none;
    }
    
    .save-btn{
        width:100%;
        margin-top:20px;
        padding:14px;
        border:none;
        border-radius:10px;
        background:#2ecc71;
        color:white;
        cursor:pointer;
    }
    
    .save-btn:hover{
        background:#27ae60;
    }
    
    </style>