import { useQuery, useMutation } from '@tanstack/react-query';
import api from '../api/axios.config';

// Auth
export const useLogin = () => {
    return useMutation({
        mutationFn: async ({ email, password }) => {
            const response = await api.post('/auth/login', { username: email, password });
            return response.data;
        }
    });
};

// Users
export const useUsers = (page = 0, limit = 10) => {
    return useQuery({
        queryKey: ['users', page, limit],
        queryFn: async () => {
            const response = await api.get(`/users/?skip=${page * limit}&limit=${limit}`);
            return response.data;
        }
    });
};

// Dashboard Stats (Mock for now, real endpoint needed later)
export const useDashboardStats = () => {
    return useQuery({
        queryKey: ['dashboardStats'],
        queryFn: async () => {
            // Mock data as backend endpoint /analytics/dashboard is not ready in initial pass
            return {
                totalUsers: 1543,
                activeUsers: 320,
                revenue: 12500,
                newSignups: 45
            };
        }
    });
};
