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
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Progress } from '@/components/ui/progress';
import { useLanguage } from '@/contexts/LanguageContext';
import { mockAssets, mockPortfolioMetrics } from '@/lib/mockData';
import { Plus, TrendingUp, TrendingDown, AlertTriangle } from 'lucide-react';
import { toast } from 'sonner';

export default function PortfolioPage() {
  const { t } = useLanguage();
  const [assets, setAssets] = useState(mockAssets);
  const [showAddDialog, setShowAddDialog] = useState(false);
  const [isOptimizing, setIsOptimizing] = useState(false);
  const [newAsset, setNewAsset] = useState({
    symbol: '',
    quantity: '',
    price: '',
  });

  const handleAddAsset = () => {
    if (!newAsset.symbol || !newAsset.quantity || !newAsset.price) {
      toast.error('Please fill all fields');
      return;
    }

    const asset = {
      id: String(assets.length + 1),
      symbol: newAsset.symbol.toUpperCase(),
      name: `${newAsset.symbol.toUpperCase()} Inc.`,
      quantity: Number(newAsset.quantity),
      price: Number(newAsset.price),
      value: Number(newAsset.quantity) * Number(newAsset.price),
      allocation: 0, // Calculate based on total
      change24h: 0,
    };

    setAssets([...assets, asset]);
    setShowAddDialog(false);
    setNewAsset({ symbol: '', quantity: '', price: '' });
    toast.success('Asset added successfully');
  };

  const handleOptimize = () => {
    setIsOptimizing(true);
    setTimeout(() => {
      setIsOptimizing(false);
      toast.success('Portfolio optimized successfully');
    }, 2000);
  };

  const totalValue = assets.reduce((sum, asset) => sum + asset.value, 0);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">{t.portfolio.title}</h1>
          <p className="text-muted-foreground mt-2">
            Manage your investment portfolio
          </p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" onClick={() => setShowAddDialog(true)}>
            <Plus className="h-4 w-4 mr-2" />
            {t.portfolio.addAsset}
          </Button>
          <Button onClick={handleOptimize} disabled={isOptimizing}>
            {isOptimizing ? t.common.loading : t.portfolio.optimizePortfolio}
          </Button>
        </div>
      </div>

      {/* Risk Warning Alert */}
      {mockPortfolioMetrics.riskScore > 6 && (
        <Alert variant="destructive">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>{t.portfolio.riskWarning}</AlertDescription>
        </Alert>
      )}

      {/* Summary Cards */}
      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">
              {t.portfolio.totalValue}
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              ${totalValue.toLocaleString()}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">
              {t.portfolio.assets}
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{assets.length}</div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">
              {t.dashboard.riskScore}
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {mockPortfolioMetrics.riskScore}/10
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Portfolio Table */}
      <Card>
        <CardHeader>
          <CardTitle>Holdings</CardTitle>
          <CardDescription>Your current investment positions</CardDescription>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>{t.portfolio.symbol}</TableHead>
                <TableHead>{t.portfolio.quantity}</TableHead>
                <TableHead>{t.portfolio.value}</TableHead>
                <TableHead>{t.portfolio.allocation}</TableHead>
                <TableHead>24h Change</TableHead>
                <TableHead className="text-right">{t.portfolio.actions}</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {assets.map((asset) => (
                <TableRow key={asset.id}>
                  <TableCell className="font-medium">
                    <div>
                      <div className="font-semibold">{asset.symbol}</div>
                      <div className="text-sm text-muted-foreground">
                        {asset.name}
                      </div>
                    </div>
                  </TableCell>
                  <TableCell>{asset.quantity}</TableCell>
                  <TableCell>${asset.value.toLocaleString()}</TableCell>
                  <TableCell>
                    <div className="space-y-1">
                      <div className="text-sm">{asset.allocation.toFixed(1)}%</div>
                      <Progress value={asset.allocation} className="h-1" />
                    </div>
                  </TableCell>
                  <TableCell>
                    <div
                      className={`flex items-center gap-1 ${
                        asset.change24h >= 0
                          ? 'text-green-600 dark:text-green-400'
                          : 'text-red-600 dark:text-red-400'
                      }`}
                    >
                      {asset.change24h >= 0 ? (
                        <TrendingUp className="h-3 w-3" />
                      ) : (
                        <TrendingDown className="h-3 w-3" />
                      )}
                      <span className="text-sm font-medium">
                        {asset.change24h > 0 ? '+' : ''}
                        {asset.change24h.toFixed(1)}%
                      </span>
                    </div>
                  </TableCell>
                  <TableCell className="text-right">
                    <Button variant="ghost" size="sm">
                      {t.common.edit}
                    </Button>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Add Asset Dialog */}
      <Dialog open={showAddDialog} onOpenChange={setShowAddDialog}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>{t.portfolio.addAsset}</DialogTitle>
            <DialogDescription>
              Add a new asset to your portfolio
            </DialogDescription>
          </DialogHeader>
          <div className="space-y-4 py-4">
            <div className="space-y-2">
              <Label htmlFor="symbol">{t.portfolio.symbol}</Label>
              <Input
                id="symbol"
                placeholder="AAPL"
                value={newAsset.symbol}
                onChange={(e) =>
                  setNewAsset({ ...newAsset, symbol: e.target.value })
                }
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="quantity">{t.portfolio.quantity}</Label>
              <Input
                id="quantity"
                type="number"
                placeholder="10"
                value={newAsset.quantity}
                onChange={(e) =>
                  setNewAsset({ ...newAsset, quantity: e.target.value })
                }
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="price">Price per Share</Label>
              <Input
                id="price"
                type="number"
                placeholder="150.00"
                value={newAsset.price}
                onChange={(e) =>
                  setNewAsset({ ...newAsset, price: e.target.value })
                }
              />
            </div>
          </div>
          <DialogFooter>
            <Button variant="outline" onClick={() => setShowAddDialog(false)}>
              {t.common.cancel}
            </Button>
            <Button onClick={handleAddAsset}>{t.common.save}</Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  );
}
