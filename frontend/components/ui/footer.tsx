import React from 'react';
import { MotionWrapper } from '@/components/animations/motion-wrapper';

export const Footer: React.FC = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="bg-surface border-t border-secondary/20 py-8">
      <div className="container mx-auto px-4">
        <div className="flex flex-col md:flex-row justify-between items-center">
          <MotionWrapper variant="fadeIn">
            <div className="text-center md:text-left mb-4 md:mb-0">
              <h3 className="text-lg font-bold bg-gradient-to-r from-neon-blue to-neon-purple bg-clip-text text-transparent">
                Todo App
              </h3>
              <p className="text-secondary mt-1">Streamline your productivity</p>
            </div>
          </MotionWrapper>

          <div className="flex space-x-6">
            <a href="#" className="text-secondary hover:text-neon-blue transition-colors">
              Terms
            </a>
            <a href="#" className="text-secondary hover:text-neon-blue transition-colors">
              Privacy
            </a>
            <a href="#" className="text-secondary hover:text-neon-blue transition-colors">
              Contact
            </a>
          </div>
        </div>

        <div className="mt-8 pt-8 border-t border-secondary/20 text-center">
          <p className="text-secondary">
            © {currentYear} Todo App. All rights reserved. Made with ❤️ using Next.js and Neon styling.
          </p>
        </div>
      </div>
    </footer>
  );
};