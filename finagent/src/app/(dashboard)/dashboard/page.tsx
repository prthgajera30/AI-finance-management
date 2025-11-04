'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { Progress } from '@/components/ui/progress';
import { useLanguage } from '@/contexts/LanguageContext';
import { 
  mockPortfolioMetrics, 
  mockPortfolioHistory, 
  mockTrendsData 
} from '@/lib/mockData';
import { PortfolioChart } from '@/components/charts/PortfolioChart';
import { TrendsChart } from '@/components/charts/TrendsChart';
import { TrendingUp, Shield, LineChart as LineChartIcon } from 'lucide-react';
import { toast } from 'sonner';

export default function DashboardPage() {
  const { t } = useLanguage();
  const [isOptimizing, setIsOptimizing] = useState(false);
  const [optimizationProgress, setOptimizationProgress] = useState(0);
  const [showOptimizationDialog, setShowOptimizationDialog] = useState(false);

  const handleOptimize = () => {
    setShowOptimizationDialog(true);
    setIsOptimizing(true);
    setOptimizationProgress(0);

    // Simulate optimization progress
    const interval = setInterval(() => {
      setOptimizationProgress((prev) => {
        if (prev >= 100) {
          clearInterval(interval);
          setIsOptimizing(false);
          toast.success(t.dashboard.optimizationComplete);
          return 100;
        }
        return prev + 10;
      });
    }, 300);
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold">{t.dashboard.title}</h1>
        <p className="text-muted-foreground mt-2">
          Monitor your portfolio performance and get AI-powered insights
        </p>
      </div>

      {/* Metrics Cards */}
      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">
              {t.dashboard.portfolioValue}
            </CardTitle>
            <TrendingUp className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              ${mockPortfolioMetrics.totalValue.toLocaleString()}
            </div>
            <p className="text-xs text-muted-foreground mt-1">
              +{mockPortfolioMetrics.expectedReturn}% expected return
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">
              {t.dashboard.riskScore}
            </CardTitle>
            <Shield className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {mockPortfolioMetrics.riskScore}/10
            </div>
            <p className="text-xs text-muted-foreground mt-1">
              Moderate risk level
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">
              Sharpe Ratio
            </CardTitle>
            <LineChartIcon className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {mockPortfolioMetrics.sharpeRatio}
            </div>
            <p className="text-xs text-muted-foreground mt-1">
              Excellent risk-adjusted returns
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Tabs with Charts */}
      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <div>
              <CardTitle>{t.dashboard.title}</CardTitle>
              <CardDescription>
                Detailed analytics and optimization tools
              </CardDescription>
            </div>
            <Button onClick={handleOptimize}>
              {t.dashboard.runOptimization}
            </Button>
          </div>
        </CardHeader>
        <CardContent>
          <Tabs defaultValue="overview" className="space-y-4">
            <TabsList>
              <TabsTrigger value="overview">{t.dashboard.overview}</TabsTrigger>
              <TabsTrigger value="trends">{t.dashboard.trends}</TabsTrigger>
              <TabsTrigger value="optimizer">{t.dashboard.optimizer}</TabsTrigger>
            </TabsList>

            <TabsContent value="overview" className="space-y-4">
              <div className="space-y-2">
                <h3 className="text-lg font-semibold">Portfolio Performance</h3>
                <p className="text-sm text-muted-foreground">
                  Track your portfolio against market benchmark
                </p>
              </div>
              <PortfolioChart data={mockPortfolioHistory} />
            </TabsContent>

            <TabsContent value="trends" className="space-y-4">
              <div className="space-y-2">
                <h3 className="text-lg font-semibold">Weekly Trends</h3>
                <p className="text-sm text-muted-foreground">
                  Daily portfolio value for the current week
                </p>
              </div>
              <TrendsChart data={mockTrendsData} />
            </TabsContent>

            <TabsContent value="optimizer" className="space-y-4">
              <div className="space-y-4">
                <div className="space-y-2">
                  <h3 className="text-lg font-semibold">AI Portfolio Optimizer</h3>
                  <p className="text-sm text-muted-foreground">
                    Use machine learning to optimize your asset allocation
                  </p>
                </div>
                <Card>
                  <CardContent className="pt-6">
                    <div className="space-y-4">
                      <div className="flex items-center justify-between">
                        <span className="text-sm font-medium">Risk Tolerance</span>
                        <span className="text-sm text-muted-foreground">Moderate</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-sm font-medium">Investment Horizon</span>
                        <span className="text-sm text-muted-foreground">5-10 years</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <span className="text-sm font-medium">Optimization Goal</span>
                        <span className="text-sm text-muted-foreground">Max Sharpe Ratio</span>
                      </div>
                      <Button className="w-full" onClick={handleOptimize}>
                        {t.dashboard.runOptimization}
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </TabsContent>
          </Tabs>
        </CardContent>
      </Card>

      {/* Optimization Dialog */}
      <Dialog open={showOptimizationDialog} onOpenChange={setShowOptimizationDialog}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>
              {isOptimizing ? t.dashboard.optimizing : t.dashboard.optimizationComplete}
            </DialogTitle>
            <DialogDescription>
              {isOptimizing
                ? 'AI is analyzing your portfolio and market conditions...'
                : 'Your optimized portfolio allocation is ready to review.'}
            </DialogDescription>
          </DialogHeader>
          <div className="space-y-4 py-4">
            <Progress value={optimizationProgress} />
            <p className="text-sm text-center text-muted-foreground">
              {optimizationProgress}% complete
            </p>
          </div>
          {!isOptimizing && (
            <Button onClick={() => setShowOptimizationDialog(false)} className="w-full">
              {t.dashboard.viewResults}
            </Button>
          )}
        </DialogContent>
      </Dialog>
    </div>
  );
}
