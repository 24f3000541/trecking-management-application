<template>

    <div class="users-page">
    
        <div class="page-header">
    
            <div>
                <h1>Manage Users</h1>
                <p>View and manage all registered users.</p>
            </div>
    
            <input
                type="text"
                placeholder="Search User..."
            >
    
        </div>
    
        <div class="table-card">
    
            <table>
    
                <thead>
    
                    <tr>
    
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Bookings</th>
                        <th>Status</th>
                        <th>Actions</th>
    
                    </tr>
    
                </thead>
    
                <tbody>
    
                    <tr>
    
                        <td>Chetan Varma</td>
    
                        <td>chetan@gmail.com</td>
    
                        <td>9876543210</td>
    
                        <td>6</td>
    
                        <td>
                            <span class="active">
                                Active
                            </span>
                        </td>
    
                        <td>
    
                            <button
                                class="view-btn"
                                @click="showModal=true"
                            >
                                View
                            </button>
    
                            <button class="suspend-btn">
                                Suspend
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>Rahul Sharma</td>
    
                        <td>rahul@gmail.com</td>
    
                        <td>9123456780</td>
    
                        <td>3</td>
    
                        <td>
                            <span class="inactive">
                                Suspended
                            </span>
                        </td>
    
                        <td>
    
                            <button
                                class="view-btn"
                                @click="showModal=true"
                            >
                                View
                            </button>
    
                            <button class="activate-btn">
                                Activate
                            </button>
    
                        </td>
    
                    </tr>
    
                </tbody>
    
            </table>
    
        </div>
    
        <UserDetailsModal
            v-if="showModal"
            @close="showModal=false"
        />
    
    </div>
    
    </template>
    
    <script setup>
    
    import { ref } from 'vue'
    import UserDetailsModal from '@/components/UserDetailsModal.vue'
    
    const showModal=ref(false)
    
    </script>
    
    <style scoped>
    
    .users-page{
        padding:35px;
    }
    
    .page-header{
        display:flex;
        justify-content:space-between;
        align-items:center;
        margin-bottom:30px;
    }
    
    .page-header h1{
        font-size:2rem;
        margin-bottom:8px;
    }
    
    .page-header p{
        color:#6b7280;
    }
    
    .page-header input{
        width:300px;
        padding:12px 16px;
        border:1px solid #ddd;
        border-radius:10px;
        outline:none;
    }
    
    .table-card{
        background:#fff;
        border-radius:16px;
        padding:20px;
        box-shadow:0 8px 20px rgba(0,0,0,.08);
        overflow-x:auto;
    }
    
    table{
        width:100%;
        border-collapse:collapse;
    }
    
    th,
    td{
        padding:16px;
        text-align:left;
        border-bottom:1px solid #eee;
    }
    
    .active,
    .inactive{
        color:#fff;
        padding:6px 14px;
        border-radius:20px;
        font-size:13px;
    }
    
    .active{
        background:#22c55e;
    }
    
    .inactive{
        background:#ef4444;
    }
    
    .view-btn{
        border:none;
        background:#3b82f6;
        color:#fff;
        padding:8px 14px;
        border-radius:8px;
        cursor:pointer;
        margin-right:10px;
    }
    
    .view-btn:hover{
        background:#2563eb;
    }
    
    .suspend-btn{
        border:none;
        background:#ef4444;
        color:#fff;
        padding:8px 14px;
        border-radius:8px;
        cursor:pointer;
    }
    
    .suspend-btn:hover{
        background:#dc2626;
    }
    
    .activate-btn{
        border:none;
        background:#22c55e;
        color:#fff;
        padding:8px 14px;
        border-radius:8px;
        cursor:pointer;
    }
    
    .activate-btn:hover{
        background:#16a34a;
    }
    
    @media(max-width:768px){
    
        .page-header{
            flex-direction:column;
            align-items:flex-start;
            gap:20px;
        }
    
        .page-header input{
            width:100%;
        }
    
    }
    
</style>