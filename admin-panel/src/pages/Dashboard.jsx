import React from 'react';
import { Grid, Paper, Typography, Box } from '@mui/material';
import { useDashboardStats } from '../hooks/useData';

export default function Dashboard() {
    const { data: stats, isLoading } = useDashboardStats();

    if (isLoading) return <Typography>Loading...</Typography>;

    return (
        <Box>
            <Typography variant="h4" gutterBottom>Dashboard</Typography>
            <Grid container spacing={3}>
                <Grid item xs={12} sm={6} md={3}>
                    <Paper sx={{ p: 2, display: 'flex', flexDirection: 'column', height: 140 }}>
                        <Typography component="h2" variant="h6" color="primary" gutterBottom>Total Users</Typography>
                        <Typography component="p" variant="h3">{stats.totalUsers}</Typography>
                    </Paper>
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                    <Paper sx={{ p: 2, display: 'flex', flexDirection: 'column', height: 140 }}>
                        <Typography component="h2" variant="h6" color="primary" gutterBottom>Active Users</Typography>
                        <Typography component="p" variant="h3">{stats.activeUsers}</Typography>
                    </Paper>
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                    <Paper sx={{ p: 2, display: 'flex', flexDirection: 'column', height: 140 }}>
                        <Typography component="h2" variant="h6" color="primary" gutterBottom>Revenue</Typography>
                        <Typography component="p" variant="h3">${stats.revenue}</Typography>
                    </Paper>
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                    <Paper sx={{ p: 2, display: 'flex', flexDirection: 'column', height: 140 }}>
                        <Typography component="h2" variant="h6" color="primary" gutterBottom>New Signups</Typography>
                        <Typography component="p" variant="h3">{stats.newSignups}</Typography>
                    </Paper>
                </Grid>
            </Grid>
        </Box>
    );
}
