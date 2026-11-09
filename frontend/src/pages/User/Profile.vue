<template>
    <div class="profile-page">
        <header class="page-header">
            <div>
                <span class="eyebrow">YOUR ACCOUNT</span>
                <h1>My Profile</h1>
                <p>Manage your personal information and account details.</p>
            </div>
        </header>

        <div class="profile-card">
            <!-- Profile header -->
            <div class="profile-header">
                <div class="profile-avatar">
                    <i class="bi bi-person-circle"></i>
                </div>

                <div class="profile-heading">
                    <h2>{{ profile.username || 'Your Profile' }}</h2>
                    <p>{{ profile.email || 'Your account information' }}</p>
                    <span class="role-badge">{{ profile.role || 'USER' }}</span>
                </div>
            </div>

            <div class="section-divider"></div>

            <!-- Feedback messages -->
            <div v-if="successMessage" class="feedback success-message" role="status">
                <i class="bi bi-check-circle-fill"></i>
                {{ successMessage }}
            </div>

            <div v-if="errorMessage" class="feedback error-message" role="alert">
                <i class="bi bi-exclamation-circle-fill"></i>
                {{ errorMessage }}
            </div>

            <!-- Personal Information -->
            <section class="profile-section">
                <div class="section-heading">
                    <h2>Personal Information</h2>
                    <p>Keep your account information up to date.</p>
                </div>

                <form @submit.prevent="saveProfile">
                    <div class="form-grid">
                        <div class="input-group">
                            <label for="username">Username</label>
                            <input id="username" v-model.trim="profile.username" type="text"
                                placeholder="Enter your username" autocomplete="username"
                                maxlength="80" required :disabled="loading || saving">
                        </div>

                        <div class="input-group">
                            <label for="email">Email Address</label>
                            <input id="email" v-model.trim="profile.email" type="email"
                                placeholder="Enter your email" autocomplete="email"
                                maxlength="120" required :disabled="loading || saving">
                        </div>

                        <div class="input-group">
                            <label for="phone">Phone Number</label>
                            <input id="phone" v-model.trim="profile.phone" type="tel"
                                placeholder="Enter your phone number" autocomplete="tel"
                                maxlength="20" :disabled="loading || saving">
                        </div>

                        <div class="input-group">
                            <label for="role">Account Role</label>
                            <input id="role" :value="profile.role || 'Loading...'" type="text" disabled>
                        </div>
                    </div>

                    <div class="form-actions">
                        <button type="button" class="reset-btn" @click="getProfile"
                            :disabled="loading || saving">
                            <i class="bi bi-arrow-counterclockwise"></i>
                            Reload Profile
                        </button>

                        <button type="submit" class="save-btn" :disabled="loading || saving">
                            <i :class="saving ? 'bi bi-arrow-repeat' : 'bi bi-check2-circle'"></i>
                            {{ saving ? 'Saving...' : 'Save Changes' }}
                        </button>
                    </div>
                </form>
            </section>

            <!-- Change Password / Security -->
            <section class="profile-section security-section">
                <div class="section-heading">
                    <h2>Security</h2>
                    <p>Keep your TrekMate account secure by updating your password.</p>
                </div>

                <div
                    v-if="passwordSuccess"
                    class="feedback success-message"
                    role="status"
                >
                    <i class="bi bi-check-circle-fill"></i>
                    {{ passwordSuccess }}
                </div>

                <div
                    v-if="passwordError"
                    class="feedback error-message"
                    role="alert"
                >
                    <i class="bi bi-exclamation-circle-fill"></i>
                    {{ passwordError }}
                </div>

                <form @submit.prevent="changePassword">
                    <div class="password-form">
                        <div class="input-group">
                            <label for="current-password">Current Password</label>
                            <input
                                id="current-password"
                                v-model="passwordForm.current_password"
                                type="password"
                                autocomplete="current-password"
                                placeholder="Enter your current password"
                                required
                                minlength="1"
                                :disabled="changingPassword"
                            >
                        </div>

                        <div class="input-group">
                            <label for="new-password">New Password</label>
                            <input
                                id="new-password"
                                v-model="passwordForm.new_password"
                                type="password"
                                autocomplete="new-password"
                                placeholder="Enter your new password"
                                minlength="8"
                                required
                                :disabled="changingPassword"
                            >
                            <small>Use at least 8 characters.</small>
                        </div>

                        <div class="input-group">
                            <label for="confirm-password">Confirm New Password</label>
                            <input
                                id="confirm-password"
                                v-model="passwordForm.confirm_password"
                                type="password"
                                autocomplete="new-password"
                                placeholder="Re-enter your new password"
                                minlength="8"
                                required
                                :disabled="changingPassword"
                            >
                        </div>
                    </div>

                    <div class="form-actions password-actions">
                        <button
                            type="submit"
                            class="save-btn"
                            :disabled="changingPassword"
                        >
                            <i
                                :class="changingPassword
                                    ? 'bi bi-arrow-repeat'
                                    : 'bi bi-shield-lock'"
                            ></i>
                            {{ changingPassword ? 'Updating Password...' : 'Change Password' }}
                        </button>
                    </div>
                </form>
            </section>


            <div v-if="loading" class="loading-message">
                <i class="bi bi-arrow-repeat"></i>
                Loading profile...
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '@/services/api';
const profile = ref({
    username:'',
    email:'',
    phone:'',
    role:''
});
const loading = ref(false);
const saving = ref(false);
const successMessage = ref('');
const errorMessage = ref('');

const changingPassword = ref(false)
const passwordSuccess = ref('')
const passwordError = ref('')

const passwordForm = ref({
    current_password: '',
    new_password: '',
    confirm_password: ''
})

const changePassword = async () => {
    passwordError.value = ''
    passwordSuccess.value = ''

    if (passwordForm.value.new_password.length < 8) {
        passwordError.value = 'New password must contain at least 8 characters.'
        return
    }

    if (
        passwordForm.value.new_password !==
        passwordForm.value.confirm_password
    ) {
        passwordError.value = 'New passwords do not match.'
        return
    }

    if (
        passwordForm.value.current_password ===
        passwordForm.value.new_password
    ) {
        passwordError.value =
            'Your new password must differ from your current password.'
        return
    }

    changingPassword.value = true

    try {
        const response = await api.put('/user/change-password', {
            current_password: passwordForm.value.current_password,
            new_password: passwordForm.value.new_password
        })

        passwordSuccess.value =
            response.data.message || 'Password changed successfully.'

        passwordForm.value = {
            current_password: '',
            new_password: '',
            confirm_password: ''
        }
    } catch (error) {
        console.error('Password change error:', error)

        passwordError.value =
            error.response?.data?.message ||
            'Unable to change password. Please try again.'
    } finally {
        changingPassword.value = false
    }
}

const getProfile = async () => {
    loading.value = true;
    errorMessage.value = '';
    successMessage.value='';
    try {
        const response = await api.get('/user/profile');
        profile.value=response.data.user;
    } catch (error) {
        errorMessage.value = error.response?.data?.message || 'Unable to Load Profile';
    } finally {
        loading.value = false;
    }
}
const saveProfile = async () => {
    saving.value = true;
    errorMessage.value = '';
    successMessage.value='';
    try {
        const response = await api.put('/user/profile',{
            username: profile.value.username.trim(),
            email: profile.value.email.trim(),
            phone: profile.value.phone.trim() 
        })
        profile.value=response.data.user;
        successMessage.value=response.data.message || 'Profile updated successfully';
    } catch (error) {
        errorMessage.value = error.response?.data?.message || 'Unable to Save Profile';
    } finally {
        saving.value = false;
    }
}
onMounted(() => {
    getProfile();
});
</script>


<style scoped>
.profile-page {
    min-height: 100vh;
    padding: 35px;
    background: #f4f6f9;
    color: #1f2937;
}

.page-header {
    margin-bottom: 28px;
}

.eyebrow {
    color: #27845b;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.page-header h1 {
    margin: 8px 0;
    font-size: 30px;
    font-weight: 700;
}

.page-header p {
    margin: 0;
    color: #6b7280;
}

.profile-card {
    max-width: 1000px;
    margin: 0 auto;
    padding: 35px;
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 18px;
    box-shadow: 0 6px 22px rgba(0, 0, 0, 0.05);
}

.profile-header {
    display: flex;
    align-items: center;
    gap: 22px;
    margin-bottom: 28px;
}

.profile-avatar {
    display: grid;
    place-items: center;
    flex-shrink: 0;
    width: 90px;
    height: 90px;
    border-radius: 50%;
    background: #e7f5ed;
    color: #27845b;
    font-size: 64px;
}

.profile-heading h2 {
    margin: 0 0 7px;
    font-size: 23px;
    color: #1f2937;
}

.profile-heading p {
    margin: 0 0 12px;
    color: #6b7280;
    overflow-wrap: anywhere;
}

.role-badge {
    display: inline-block;
    padding: 5px 12px;
    border-radius: 20px;
    background: #e7f5ed;
    color: #166534;
    font-size: 12px;
    font-weight: 700;
}

.section-divider {
    height: 1px;
    margin-bottom: 30px;
    background: #e5e7eb;
}

.profile-section {
    padding-bottom: 10px;
}

.section-heading {
    margin-bottom: 25px;
}

.section-heading h2 {
    margin: 0 0 7px;
    font-size: 21px;
    color: #1f2937;
}

.section-heading p {
    margin: 0;
    color: #6b7280;
    font-size: 14px;
}

.form-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 24px;
}

.input-group {
    display: flex;
    flex-direction: column;
    gap: 9px;
    min-width: 0;
}

.input-group label {
    color: #374151;
    font-size: 14px;
    font-weight: 600;
}

.input-group input {
    box-sizing: border-box;
    width: 100%;
    padding: 13px 15px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    outline: none;
    background: #ffffff;
    color: #1f2937;
    font-size: 14px;
    transition: border-color 0.2s, box-shadow 0.2s;
}

.input-group input:focus {
    border-color: #27845b;
    box-shadow: 0 0 0 3px rgba(39, 132, 91, 0.12);
}

.input-group input:disabled {
    background: #f3f4f6;
    color: #6b7280;
    cursor: not-allowed;
}

.form-actions {
    display: flex;
    justify-content: flex-end;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 32px;
}

.save-btn,
.reset-btn {
    display: inline-flex;
    justify-content: center;
    align-items: center;
    gap: 8px;
    padding: 12px 20px;
    border: none;
    border-radius: 9px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.2s, transform 0.2s;
}

.save-btn {
    background: #27845b;
    color: white;
}

.save-btn:hover:not(:disabled) {
    background: #1d6846;
    transform: translateY(-1px);
}

.reset-btn {
    border: 1px solid #d1d5db;
    background: white;
    color: #4b5563;
}

.reset-btn:hover:not(:disabled) {
    background: #f3f4f6;
}

.save-btn:disabled,
.reset-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

.feedback {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    margin-bottom: 22px;
    padding: 13px 15px;
    border-radius: 9px;
    font-size: 14px;
}

.success-message {
    background: #dcfce7;
    color: #166534;
}

.error-message {
    background: #fee2e2;
    color: #991b1b;
}

.loading-message {
    padding-top: 15px;
    color: #6b7280;
    font-size: 13px;
}

@media (max-width: 768px) {
    .profile-page {
        padding: 22px 15px;
    }

    .profile-card {
        padding: 22px;
    }

    .form-grid {
        grid-template-columns: 1fr;
        gap: 18px;
    }

    .profile-avatar {
        width: 70px;
        height: 70px;
        font-size: 50px;
    }

    .profile-heading h2 {
        font-size: 19px;
    }
}

@media (max-width: 450px) {
    .profile-header {
        align-items: flex-start;
        gap: 14px;
    }

    .form-actions {
        flex-direction: column-reverse;
    }

    .save-btn,
    .reset-btn {
        width: 100%;
    }
}

/* Change Password section */
.security-section {
    margin-top: 36px;
    padding-top: 30px;
    border-top: 1px solid #e5e7eb;
}

.password-form {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 22px;
    margin-top: 22px;
}

.password-form .input-group input {
    width: 100%;
    box-sizing: border-box;
}

.password-form .input-group small {
    margin-top: 7px;
    color: #6b7280;
    font-size: 13px;
}

.password-actions {
    justify-content: flex-end;
    margin-top: 24px;
}

.save-btn:disabled {
    opacity: 0.65;
    cursor: not-allowed;
}

@media (max-width: 768px) {
    .password-form {
        grid-template-columns: minmax(0, 1fr);
    }
}

</style>