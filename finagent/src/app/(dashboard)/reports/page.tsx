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
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from '@/components/ui/accordion';
import { Textarea } from '@/components/ui/textarea';
import { Separator } from '@/components/ui/separator';
import { useLanguage } from '@/contexts/LanguageContext';
import { mockReports } from '@/lib/mockData';
import { FileDown, Languages, Calendar } from 'lucide-react';
import { toast } from 'sonner';

export default function ReportsPage() {
  const { t, language, setLanguage } = useLanguage();
  const [notes, setNotes] = useState('');

  const currentReport = mockReports[0];
  const pastReports = mockReports.slice(1);

  const handleExport = () => {
    toast.success('Report exported successfully');
  };

  const handleTranslate = () => {
    const newLanguage = language === 'en' ? 'de' : 'en';
    setLanguage(newLanguage);
    toast.success(`Language switched to ${newLanguage === 'en' ? 'English' : 'Deutsch'}`);
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">{t.reports.title}</h1>
          <p className="text-muted-foreground mt-2">
            View and manage your portfolio analysis reports
          </p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" onClick={handleTranslate}>
            <Languages className="h-4 w-4 mr-2" />
            {t.reports.translate}
          </Button>
          <Button onClick={handleExport}>
            <FileDown className="h-4 w-4 mr-2" />
            {t.reports.exportPDF}
          </Button>
        </div>
      </div>

      {/* Current Report */}
      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <div>
              <CardTitle>{t.reports.currentReport}</CardTitle>
              <CardDescription className="flex items-center gap-2 mt-2">
                <Calendar className="h-4 w-4" />
                {t.reports.generatedOn}: {currentReport.date}
              </CardDescription>
            </div>
          </div>
        </CardHeader>
        <CardContent className="space-y-6">
          <div>
            <h3 className="text-lg font-semibold mb-2">{currentReport.title}</h3>
            <p className="text-muted-foreground">{currentReport.summary}</p>
          </div>

          <Separator />

          <div>
            <h4 className="font-semibold mb-2">{t.reports.riskAnalysis}</h4>
            <p className="text-sm text-muted-foreground">
              {currentReport.riskAnalysis}
            </p>
          </div>

          <Separator />

          <div>
            <h4 className="font-semibold mb-2">{t.reports.performance}</h4>
            <p className="text-sm text-muted-foreground">
              {currentReport.performance}
            </p>
          </div>

          <Separator />

          <div>
            <h4 className="font-semibold mb-2">{t.reports.recommendations}</h4>
            <ul className="space-y-2">
              {currentReport.recommendations.map((rec, index) => (
                <li
                  key={index}
                  className="flex items-start gap-2 text-sm text-muted-foreground"
                >
                  <span className="text-primary mt-1">•</span>
                  <span>{rec}</span>
                </li>
              ))}
            </ul>
          </div>
        </CardContent>
      </Card>

      {/* Notes Section */}
      <Card>
        <CardHeader>
          <CardTitle>{t.reports.notes}</CardTitle>
          <CardDescription>Add your personal notes and observations</CardDescription>
        </CardHeader>
        <CardContent>
          <Textarea
            placeholder={t.reports.addNote}
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            className="min-h-[120px]"
          />
          <div className="flex justify-end mt-4">
            <Button onClick={() => toast.success('Notes saved')}>
              {t.common.save}
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* Past Reports */}
      <Card>
        <CardHeader>
          <CardTitle>{t.reports.pastReports}</CardTitle>
          <CardDescription>Access your historical analysis reports</CardDescription>
        </CardHeader>
        <CardContent>
          <Accordion type="single" collapsible className="w-full">
            {pastReports.map((report, index) => (
              <AccordionItem key={report.id} value={`report-${index}`}>
                <AccordionTrigger>
                  <div className="flex items-center gap-3">
                    <Calendar className="h-4 w-4 text-muted-foreground" />
                    <div className="text-left">
                      <div className="font-medium">{report.title}</div>
                      <div className="text-sm text-muted-foreground">
                        {report.date}
                      </div>
                    </div>
                  </div>
                </AccordionTrigger>
                <AccordionContent>
                  <div className="space-y-4 pt-4">
                    <div>
                      <h5 className="font-semibold mb-1 text-sm">Summary</h5>
                      <p className="text-sm text-muted-foreground">
                        {report.summary}
                      </p>
                    </div>

                    <Separator />

                    <div>
                      <h5 className="font-semibold mb-1 text-sm">
                        {t.reports.riskAnalysis}
                      </h5>
                      <p className="text-sm text-muted-foreground">
                        {report.riskAnalysis}
                      </p>
                    </div>

                    <Separator />

                    <div>
                      <h5 className="font-semibold mb-1 text-sm">
                        {t.reports.performance}
                      </h5>
                      <p className="text-sm text-muted-foreground">
                        {report.performance}
                      </p>
                    </div>

                    <Separator />

                    <div>
                      <h5 className="font-semibold mb-1 text-sm">
                        {t.reports.recommendations}
                      </h5>
                      <ul className="space-y-1">
                        {report.recommendations.map((rec, recIndex) => (
                          <li
                            key={recIndex}
                            className="flex items-start gap-2 text-sm text-muted-foreground"
                          >
                            <span className="text-primary mt-0.5">•</span>
                            <span>{rec}</span>
                          </li>
                        ))}
                      </ul>
                    </div>

                    <div className="flex justify-end pt-2">
                      <Button variant="outline" size="sm" onClick={handleExport}>
                        <FileDown className="h-3 w-3 mr-2" />
                        {t.reports.exportPDF}
                      </Button>
                    </div>
                  </div>
                </AccordionContent>
              </AccordionItem>
            ))}
          </Accordion>
        </CardContent>
      </Card>
    </div>
  );
}
